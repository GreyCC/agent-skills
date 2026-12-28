"""Preview, install or remove just the research section of Codex AGENTS.md."""
import argparse
import os
from pathlib import Path
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "shared/templates/AGENTS.md"
START = b"<!-- research-ctrl:start -->"
END = b"<!-- research-ctrl:end -->"


def update(home, apply=False, remove=False):
    target = home / "AGENTS.md"
    if target.is_symlink() or (home / "AGENTS.override.md").exists():
        raise ValueError("Inspect linked or overridden global instructions first")
    original = target.read_bytes() if target.exists() else b""
    original.decode("utf8")
    template = SOURCE.read_bytes().replace(b"\r\n", b"\n")
    block = template[template.index(START):template.index(END)+len(END)]
    newline = b"\r\n" if b"\r\n" in original else b"\n"
    block = block.replace(b"\n", newline)
    counts = original.count(START), original.count(END)
    if counts == (0, 0):
        if remove:
            return "Absent"
        new = original + (newline*2 if original else b"") + block
    elif counts == (1, 1) and original.index(START) < original.index(END):
        first = original.index(START)
        last = original.index(END) + len(END)
        if remove and original[:first].endswith(newline*2):
            first -= len(newline*2)
        new = original[:first] + (b"" if remove else block) + original[last:]
    else:
        raise ValueError("Ambiguous managed section")
    if new == original:
        return "Unchanged"
    if not apply:
        return f"Preview {target}: {len(original)} to {len(new)} bytes"
    if not home.is_dir():
        raise ValueError("Codex home must already exist")
    if target.exists():
        with tempfile.NamedTemporaryFile(dir=home, prefix="AGENTS.", suffix=".bak", delete=False) as backup:
            backup.write(original)
        print("Backup", backup.name)
    with tempfile.NamedTemporaryFile(dir=home, delete=False) as tmp:
        tmp.write(new)
    temp = Path(tmp.name)
    try:
        if (target.read_bytes() if target.exists() else b"") != original:
            raise ValueError("Concurrent change detected")
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    return f"Updated {target}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    print(update(home, args.apply, args.remove))
