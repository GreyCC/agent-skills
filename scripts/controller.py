"""Preview, install or remove the managed research section for Codex, Gemini CLI or Antigravity."""
import argparse
import os
from pathlib import Path
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "shared/templates/AGENTS.md"
START = b"<!-- research-ctrl:start -->"
END = b"<!-- research-ctrl:end -->"
AGY_FRONTMATTER = b"---\ntrigger: always_on\n---\n\n"


def _extract_block(newline=b"\n"):
    template = SOURCE.read_bytes().replace(b"\r\n", b"\n")
    block = template[template.index(START):template.index(END)+len(END)]
    return block.replace(b"\n", newline)


def _atomic_write(target, original, new, parent_dir):
    if target.exists():
        with tempfile.NamedTemporaryFile(dir=parent_dir, prefix=f"{target.stem}.", suffix=".bak", delete=False) as backup:
            backup.write(original)
        print("Backup", backup.name)
    with tempfile.NamedTemporaryFile(dir=parent_dir, delete=False) as tmp:
        tmp.write(new)
    temp = Path(tmp.name)
    try:
        if (target.read_bytes() if target.exists() else b"") != original:
            raise ValueError("Concurrent change detected")
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)


def update(home, apply=False, remove=False, *, gemini=False):
    target = home / ("GEMINI.md" if gemini else "AGENTS.md")
    if target.is_symlink() or (not gemini and (home / "AGENTS.override.md").exists()):
        raise ValueError("Inspect linked or overridden global instructions first")
    original = target.read_bytes() if target.exists() else b""
    original.decode("utf8")
    newline = b"\r\n" if b"\r\n" in original else b"\n"
    block = _extract_block(newline)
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
        raise ValueError("Host home must already exist")
    _atomic_write(target, original, new, home)
    return f"Updated {target}"


def update_antigravity(home, apply=False, remove=False):
    rules_dir = home / "rules"
    target = rules_dir / "research-ctrl.md"
    if target.is_symlink() or rules_dir.is_symlink():
        raise ValueError("Inspect linked Antigravity rules path first")
    if not target.exists():
        if remove:
            return "Absent"
        new = AGY_FRONTMATTER + _extract_block(b"\n") + b"\n"
        if not apply:
            return f"Preview {target}: 0 to {len(new)} bytes"
        if not home.is_dir():
            raise ValueError("Antigravity config directory must already exist")
        rules_dir.mkdir(parents=True, exist_ok=True)
        _atomic_write(target, b"", new, rules_dir)
        return f"Updated {target}"
    original = target.read_bytes()
    original.decode("utf8")
    counts = original.count(START), original.count(END)
    if counts != (1, 1) or original.index(START) >= original.index(END):
        raise ValueError("Ambiguous or unmanaged Antigravity research-ctrl.md")
    if remove:
        prefix = original[:original.index(START)].strip()
        suffix = original[original.index(END)+len(END):].strip()
        if prefix and prefix != AGY_FRONTMATTER.strip():
            raise ValueError("Unexpected custom content before managed block in research-ctrl.md")
        if suffix:
            raise ValueError("Unexpected custom content after managed block in research-ctrl.md")
        if not apply:
            return f"Preview remove {target}: {len(original)} to 0 bytes"
        with tempfile.NamedTemporaryFile(dir=rules_dir, prefix=f"{target.stem}.", suffix=".bak", delete=False) as backup:
            backup.write(original)
        print("Backup", backup.name)
        if target.read_bytes() != original:
            raise ValueError("Concurrent change detected")
        target.unlink()
        return f"Removed {target}"
    newline = b"\r\n" if b"\r\n" in original else b"\n"
    block = _extract_block(newline)
    first = original.index(START)
    last = original.index(END) + len(END)
    new = original[:first] + block + original[last:]
    if new == original:
        return "Unchanged"
    if not apply:
        return f"Preview {target}: {len(original)} to {len(new)} bytes"
    _atomic_write(target, original, new, rules_dir)
    return f"Updated {target}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=("codex", "antigravity", "gemini"), default="codex")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    if args.host == "antigravity":
        home = Path(os.environ.get("ANTIGRAVITY_CONFIG_HOME") or Path.home() / ".gemini/config")
        print(update_antigravity(home, args.apply, args.remove))
    elif args.host == "gemini":
        print(update(Path.home() / ".gemini", args.apply, args.remove, gemini=True))
    else:
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        print(update(home, args.apply, args.remove))
