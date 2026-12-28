"""Local structural screening only. No scheduler or approval authority."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path


def required(record, *keys):
    for key in keys:
        value = record.get(key)
        if not isinstance(value, str) or not value.strip() or re.search(
                r"TODO|PENDING|TBD|\[XX", value, re.I):
            raise ValueError(f"Missing or provisional {key}")


def gate(record):
    required(record, "author", "plan", "hypothesis", "prediction")
    review = record["gate"]
    required(review, "reviewer")
    if (review["plan"] != record["plan"] or review["verdict"] != "GO"
            or review["reviewer"].strip().casefold() == record["author"].strip().casefold()):
        raise ValueError("Independent GO required for this plan")


def artefact(root, name):
    path = (root / name).resolve(strict=True)
    if Path(name).is_absolute() or not path.is_relative_to(root) or not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Invalid evidence path {name}")
    return path


def handoff(root, record):
    gate(record)
    required(record, "config", "revision", "split", "run")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", record["revision"]) or type(record["seed"]) is not int:
        raise ValueError("Expected full revision and integer seed")
    if hashlib.sha256(artefact(root, record["config"]).read_bytes()).hexdigest() != record["config_sha256"]:
        raise ValueError("Config changed")


CHECKS = ("baseline", "rate", "checkpoint", "split", "controls", "uncertainty", "selection")


def digest(path):
    with path.open("rb") as stream:
        result = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
        return result.hexdigest()


def fingerprint(root, record):
    """Bind a review to immutable run inputs, raw files and the exact claim."""
    fields = ("author", "plan", "hypothesis", "prediction", "gate", "config", "config_sha256",
              "revision", "seed", "split", "run", "log", "metrics", "metric", "claim", "text")
    data = {key: record[key] for key in fields}
    for key in ("log", "metrics"):
        data[key + "_sha256"] = digest(artefact(root, record[key]))
    return hashlib.sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()


def independent(record, review):
    required(review, "reviewer")
    for key in ("author", "writer"):
        if key in record and review["reviewer"].strip().casefold() == record[key].strip().casefold():
            raise ValueError("Independent review required")


def evidence_review(root, record):
    review = record.get("g2")
    if not isinstance(review, dict):
        raise ValueError("Missing independent G2 evidence review")
    independent(record, review)
    required(review, "rationale")
    if review["verdict"] != "GO" or review["fingerprint"] != fingerprint(root, record):
        raise ValueError("Blocked or stale G2")
    for check in CHECKS:
        outcome = review["checks"].get(check)
        if outcome == "PASS":
            continue
        if outcome == "NA" and check in ("rate", "checkpoint"):
            required(review["exceptions"], check)
            continue
        raise ValueError(f"G2 unresolved: {check}")


def publication_review(root, record):
    review = record.get("g3")
    if not isinstance(review, dict):
        raise ValueError("Missing G3 for the final manuscript")
    independent(record, review)
    required(review, "edition", "rationale")
    if (review["verdict"] != "GO" or review["fingerprint"] != record["g2"]["fingerprint"]
            or review["edition_sha256"] != digest(artefact(root, review["edition"]))):
        raise ValueError("Blocked or stale G3")
    return review["edition"], review["edition_sha256"]


def screen(root, records, scope):
    edition = None
    if not isinstance(records, list) or not records:
        raise ValueError("Expected a non-empty array")
    seen = set()
    for r in records:
        required(r, "claim")
        if r["claim"] in seen:
            raise ValueError("Duplicate claim")
        seen.add(r["claim"])
        if scope == "draft" and r["status"] != "verified":
            if r["status"] not in ("pending", "exploratory"):
                raise ValueError("Unknown status")
            yield f"{r['claim']} [PENDING] TODO verify source and controls"
            continue
        handoff(root, r)
        required(r, "log", "metrics", "metric", "text")
        artefact(root, r["log"])
        value = json.loads(artefact(root, r["metrics"]).read_text(encoding="utf8"))[r["metric"]]
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("Invalid metric")
        if r["status"] == "verified":
            evidence_review(root, r)
        if scope != "draft":
            a = r["approval"]
            if r["status"] != "verified" or scope != r["scope"] or not isinstance(a, dict):
                raise ValueError("No verified release for this audience")
            required(r, "writer")
            required(a, "reviewer")
            if (a["reviewer"].strip().casefold() in {r[k].strip().casefold() for k in ("author", "writer")}
                    or a["verdict"] != "GO" or any(a[k] != r[k] for k in ("scope", "claim", "run", "text"))):
                raise ValueError("Independent claim approval required")
            if scope == "paper":
                current = publication_review(root, r)
                if edition and edition != current:
                    raise ValueError("Mixed paper editions")
                edition = current
        yield f"{r['claim']} {r['metric']}={value} (metadata only)"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("scope", choices=["draft", "paper", "weekly", "supervisor", "fingerprint"])
    args = parser.parse_args()
    try:
        ledger = args.ledger.resolve(strict=True)
        records = json.loads(ledger.read_text(encoding="utf8"))
        if args.scope == "fingerprint":
            for record in records:
                handoff(ledger.parent, record)
                print(record["claim"], fingerprint(ledger.parent, record))
        else:
            print(*screen(ledger.parent, records, args.scope), sep="\n")
    except (ValueError, KeyError, TypeError, OSError, AttributeError, OverflowError) as error:
        parser.exit(1, f"Blocked: {error}\n")
