"""Read-only local link and current-record checks. No remote requests or edits."""
import argparse
import hashlib
from pathlib import Path
import re
from urllib.parse import unquote

ACTIVE = {
    "research_decision.md": ("Plan",),
    "implementation_plan.md": ("Plan", "Revision", "Config SHA256"),
    "task.md": ("Plan", "Task", "Stage", "Owner", "State"),
    "handoff.md": ("Plan", "Task", "Stage", "Revision", "Config SHA256", "Mode", "Owner"),
    "checkpoint.md": ("Plan", "Task", "Stage", "Revision", "Config SHA256", "State",
                      "Owner", "Execution authority", "Next action"),
}
DEFAULT = (*ACTIVE, "README.md", "AGENTS.md", "research_knowledge.md", "experiment_decisions.md",
           "experiment_report.md")
COMPARE = ("Plan", "Task", "Revision", "Config SHA256")
ASSIGNMENT = {"checkpoint.md", "task.md", "handoff.md"}
MODES = ("REVIEW ONLY", "PLAN ONLY", "IMPLEMENT ONLY", "IMPLEMENT AND TEST",
         "EXECUTE", "MONITOR", "RECOVER", "FULL WORKFLOW")


def inside(root, base, name):
    if not name or Path(name).anchor or name.startswith(("/", "\\")):
        raise ValueError(f"Expected local relative path: {name}")
    path = (base / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Path outside project: {name}")
    if not path.exists():
        raise ValueError(f"Missing local target: {name}")
    return path


def prose(text):
    fence = None
    for line_no, line in enumerate(text.splitlines(), 1):
        start = re.match(r"^ {0,3}([`]{3,}|~{3,})(.*)$", line)
        if fence:
            if start and start[1].startswith(fence) and not start[2].strip():
                fence = None
        elif start:
            fence = start[1]
        else:
            yield line_no, line
    if fence:
        raise ValueError("Unclosed fenced block")


def metadata(text):
    """Only the first explicit Field/Value table represents current state."""
    table = False
    found = False
    fields = {}
    for _, line in prose(text):
        if not line.strip().startswith("|"):
            table = False
            continue
        cells = [s.strip().strip("`") for s in line.strip().strip("|").split("|")]
        if cells == ["Field", "Value"]:
            if found:
                raise ValueError("Multiple state tables")
            table = found = True
        elif not table:
            continue
        elif len(cells) != 2:
            raise ValueError("Malformed state table")
        elif not re.fullmatch(r":?-+:?", cells[0]):
            if cells[0] in fields:
                raise ValueError(f"Duplicate field: {cells[0]}")
            fields[cells[0]] = cells[1]
    return fields


def check(root, files=None, expected=None):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    files = files or [name for name in DEFAULT if (root / name).is_file()]
    if not files:
        raise ValueError("No standard records found. Choose --files explicitly.")
    problems, records = [], {}
    for name in files:
        path = inside(root, root, name)
        text = path.read_text(encoding="utf-8-sig")
        for n, line in prose(text):
            line = re.sub(r"`+[^`]*`+", "", line)
            for match in re.finditer(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))", line):
                target = match[1] or match[2]
                if re.match(r"^(?:https?://|mailto:|#)", target, re.I):
                    continue
                local = unquote(re.split("[?#]", target)[0])
                try:
                    inside(root, path.parent, local)
                except ValueError as exc:
                    problems.append(f"{name}:{n} {exc}")
        if path.name not in ACTIVE:
            continue
        row = metadata(text)
        records[name] = row
        for key in ACTIVE[path.name]:
            if not row.get(key) or re.search(r"\b(TODO|TBD)\b", row[key], re.I):
                problems.append(f"{name}: missing or pending {key}")
        if row.get("State") == "READY" and row.get("Blocker", "NONE").upper() != "NONE":
            problems.append(f"{name}: READY with a recorded blocker")
        if "Mode" in row and row["Mode"] not in MODES:
            problems.append(f"{name}: unknown Mode")
        if "Config SHA256" in row and not re.fullmatch(r"[0-9a-f]{64}|NA: .+", row["Config SHA256"]):
            problems.append(f"{name}: use a lowercase config digest or NA with a reason")
    if expected:
        if not any(Path(name).name == "checkpoint.md" for name in records):
            problems.append("Missing checkpoint.md for external comparison")
        records["external reference"] = expected
    assignments = {k: v for k, v in records.items()
                   if Path(k).name in ASSIGNMENT or k == "external reference"}
    for field in ("Owner", "Stage", "State", "Mode", "Execution authority"):
        seen = {name: row[field] for name, row in assignments.items() if row.get(field)}
        if len(set(seen.values())) > 1:
            problems.append(f"Stale or conflicting {field} in {', '.join(seen)}")
    for field in COMPARE:
        seen = {name: row[field] for name, row in records.items() if row.get(field)}
        if len(set(seen.values())) > 1:
            problems.append(f"Stale or conflicting {field} in {', '.join(seen)}")
    if problems:
        raise ValueError("\n".join(problems))
    return len(files), sum(Path(n).name in ACTIVE for n in records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--files", nargs="+")
    parser.add_argument("--plan")
    parser.add_argument("--revision")
    parser.add_argument("--config")
    args = parser.parse_args()
    try:
        root = args.project.resolve(strict=True)
        expected = {k: v for k, v in (("Plan", args.plan), ("Revision", args.revision)) if v}
        if args.config:
            data = inside(root, root, args.config).read_bytes()
            expected["Config SHA256"] = hashlib.sha256(data).hexdigest()
        count, active = check(root, args.files, expected)
        print(f"Checked {count} files and {active} active records. Local consistency only.")
        print("External comparisons:", ", ".join(expected) or "none. Live state unverified.")
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"Check failed: {exc}\n")
