"""Check one proposed run against local inputs and recorded permissions. Never dispatch."""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re

from check_project import ACTIVE, check as check_records, metadata
from evidence import artefact, digest, handoff, required

FIELDS = ("author", "operator", "plan", "task", "stage", "run", "hypothesis", "prediction",
          "revision", "config", "config_sha256", "split", "inputs", "seed", "mode", "command",
          "host", "resource", "device", "budget_seconds", "requested_seconds", "memory_mib",
          "stop_rule", "scheduler", "max_age_seconds")
OPTIONAL = ("parent_run", "recovery_action")
RECORDS = ("gate", "authorization", "smoke", "spent_seconds", "allocation")


def scope_digest(packet):
    """Generate an identifier for review, without certifying permission or input availability."""
    extra = set(packet).difference(FIELDS, OPTIONAL, RECORDS)
    if extra:
        raise ValueError(f"Unexpected packet fields: {sorted(extra)}")
    data = {k: packet[k] for k in FIELDS}
    data.update((k, packet[k]) for k in OPTIONAL if k in packet)
    numeric = ("budget_seconds", "requested_seconds", "memory_mib", "max_age_seconds")
    required(data, *(k for k in data if k not in (*numeric, "inputs", "seed")))
    if any(type(data[k]) is not int or data[k] < (0 if k == "max_age_seconds" else 1) for k in numeric):
        raise ValueError("Positive integer time and memory limits required")
    if type(data["seed"]) is not int or not isinstance(data["inputs"], dict):
        raise ValueError("Expected integer seed and input bindings")
    if data["resource"] not in ("cpu", "gpu") or not re.fullmatch(r"S[0-7]", data["stage"]):
        raise ValueError("Invalid resource or stage")
    if data["scheduler"] == "LOCAL":
        if data["resource"] != "cpu" or data["max_age_seconds"] != 0 or "allocation" in packet:
            raise ValueError("LOCAL is restricted to unscheduled CPU work with zero observation age")
    elif data["max_age_seconds"] == 0:
        raise ValueError("Expected positive scheduler observation age")
    if data["mode"] == "RECOVER":
        required(data, *OPTIONAL)
        if data["parent_run"] == data["run"] or "path" not in data["inputs"]["checkpoint"]:
            raise ValueError("Expected new attempt and a bound recovery checkpoint")
    elif data["mode"] != "EXECUTE" or any(k in data for k in OPTIONAL):
        raise ValueError("Expected EXECUTE or a scoped RECOVER packet")
    return hashlib.sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()


def instant(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("Time zone required")
    return stamp.astimezone(timezone.utc)


def check(root, packet, now):
    key = scope_digest(packet)
    handoff(root, packet, strict=True)
    gate, auth, smoke = (packet[k] for k in ("gate", "authorization", "smoke"))
    if gate["reviewer"].strip().casefold() == packet["operator"].strip().casefold():
        raise ValueError("Reviewer cannot launch")
    required(auth, "owner", "reference", "expires_utc")
    for name, record, verdict in (("gate", gate, "GO"), ("authorization", auth, "APPROVED"),
                                  ("smoke", smoke, "PASS")):
        if record["verdict"] != verdict or record["scope_sha256"] != key:
            raise ValueError(f"Stale or missing {name} for this scope")
    required(smoke, "log", "sha256")
    if digest(artefact(root, smoke["log"])) != smoke["sha256"]:
        raise ValueError("Changed smoke log")
    spent = packet["spent_seconds"]
    if type(spent) is not int or spent < 0 or spent + packet["requested_seconds"] > packet["budget_seconds"]:
        raise ValueError("Insufficient remaining budget")
    end = now + timedelta(seconds=packet["requested_seconds"])
    if instant(auth["expires_utc"]) < end:
        raise ValueError("Authorisation does not cover requested time")

    snapshot = metadata(artefact(root, "checkpoint.md").read_text(encoding="utf-8-sig"))
    expected = {"Plan": packet["plan"], "Task": packet["task"], "Stage": packet["stage"],
                "Revision": packet["revision"], "Config SHA256": packet["config_sha256"],
                "Execution authority": auth["reference"], "State": "READY",
                "Owner": packet["operator"], "Blocker": "NONE"}
    for field, value in expected.items():
        if snapshot.get(field) != value:
            raise ValueError(f"Stale or blocked checkpoint: {field}")

    active = [name for name in ACTIVE if (root / name).is_file()]
    check_records(root, active, dict(expected, Mode=packet["mode"]))

    if packet["scheduler"] != "LOCAL":
        lease = packet["allocation"]
        required(lease, "scheduler", "lease", "observed_utc", "expires_utc")
        if lease["scope_sha256"] != key or any(lease[k] != packet[k] for k in ("host", "device", "operator", "scheduler")):
            raise ValueError("Allocation mismatch")
        if lease["idle"] is not True or lease["status"] != "HELD":
            raise ValueError("Occupied device or uncertain lease")
        if type(lease["memory_mib"]) is not int or lease["memory_mib"] < packet["memory_mib"]:
            raise ValueError("Allocation below requested memory")
        observed = instant(lease["observed_utc"])
        # A recorded snapshot is only a preliminary check. Live ownership is still mandatory.
        if not observed <= now < instant(lease["expires_utc"]) or instant(lease["expires_utc"]) < end:
            raise ValueError("Invalid allocation window")
        if (now - observed).total_seconds() > packet["max_age_seconds"]:
            raise ValueError("Stale scheduler observation")
    return key


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path, help="One JSON object at the project root")
    parser.add_argument("--scope-digest", action="store_true", help="Only calculate a proposed scope ID")
    args = parser.parse_args()
    try:
        path = args.packet.resolve(strict=True)
        packet = json.loads(path.read_text(encoding="utf-8-sig"))
        if args.scope_digest:
            print(scope_digest(packet))
        else:
            print("Recorded checks passed:", check(path.parent, packet, datetime.now(timezone.utc)))
            print("No launch authority. Verify owner, code, budget and live allocation separately.")
    except (ValueError, KeyError, OSError, TypeError, AttributeError, OverflowError, RuntimeError) as exc:
        parser.exit(1, f"Blocked: {exc}\n")
