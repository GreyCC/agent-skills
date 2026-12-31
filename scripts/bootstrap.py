"""Create only missing project files. Preview unless --apply is explicit."""
import argparse
import os
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[1] / "shared/templates"
NAMES = ("AGENTS", "checkpoint", "research_decision", "experiment_decisions",
         "research_knowledge", "paper_blueprint")


OPTIONAL = ("implementation_plan", "task", "handoff", "experiment_report")


def bootstrap(project, apply=False, only=None):
    root = Path(project).absolute()
    for node in (root, *root.parents):
        if node.is_symlink() or getattr(node, "is_junction", lambda: False)():
            raise ValueError(f"Choose a physical project path: {node}")
    if root.exists() and not root.is_dir():
        raise ValueError("Project must be a directory")
    names = NAMES if only is None else tuple(only)
    if not names or set(names) - set(NAMES + OPTIONAL):
        raise ValueError("Choose a named project template")
    files = {name + ".md": (TEMPLATES / (name + ".md")).read_bytes() for name in names}
    targets = dict(files)
    if only is None:
        targets.update({"evidence.json": b"[]\n", "configs": None, "outputs": None})
    for name, data in targets.items():
        path = root / name
        if os.path.lexists(path) and (path.is_symlink() or getattr(path, "is_junction", lambda: False)()
                                      or not (path.is_dir() if data is None else path.is_file())):
            raise ValueError(f"Conflicting path: {path}")
    if apply:
        root.mkdir(parents=True, exist_ok=True)
    for name, data in targets.items():
        path = root / name
        if path.exists():
            print("KEEP", path)
            continue
        print("CREATE" if apply else "PREVIEW", path)
        if apply:
            if data is None:
                path.mkdir()
            else:
                with path.open("xb") as stream:
                    stream.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--only", nargs="+", choices=NAMES + OPTIONAL,
                        help="Select individual Markdown records without creating other files or folders")
    args = parser.parse_args()
    try:
        bootstrap(args.project, args.apply, args.only)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Blocked: {error}\n")
