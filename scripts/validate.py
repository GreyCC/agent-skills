#!/usr/bin/env python3
"""Validate agent-skills repository structure, YAML frontmatter, and path hygiene.

Optionally export flattened single-file SKILL.md bundles for cloud agent upload.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = REPO_ROOT / "skills"

HARDCODED_PATH_PATTERNS = [
    re.compile(r"C:\\Users\\[^\\\s]+", re.IGNORECASE),
    re.compile(r"/Users/[^/\s]+/"),
    re.compile(r"/home/[^/\s]+/"),
]

KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    block = text[4:end]
    data: dict[str, str] = {}
    lines = block.splitlines()
    for index, line in enumerate(lines):
        if line.startswith((" ", "\t")):
            continue
        key, sep, val = line.partition(":")
        key = key.strip()
        if not sep or not key or key in data:
            return None
        if val.strip() in (">-", ">", "|", "|-"):
            body = []
            for part in lines[index+1:]:
                if not part.startswith(" "):
                    break
                body.append(part.strip())
            val = " ".join(body)
        data[key] = val.strip().strip('"').strip("'")
    return data


def discover_skills() -> list[Path]:
    found: list[Path] = []
    if not SKILLS_ROOT.exists():
        return found
    for skill_md in sorted(SKILLS_ROOT.rglob("SKILL.md")):
        found.append(skill_md.parent)
    return found


BP = REPO_ROOT / "third_party/bestpaper-writing"
POLICIES = ("reliability", "playbook", "evidence", "academic-locks", "scholar-style-profile", "style-dna")


def check_dependencies(errors):
    pin = json.loads((REPO_ROOT / "dependencies.json").read_text(encoding="utf8"))["bestpaper-writing"]
    files = {f.relative_to(BP).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
             for f in BP.rglob("*") if f.is_file() and "__pycache__" not in f.parts}
    if not re.fullmatch("[a-f0-9]{40}", pin["revision"]) or files != pin["sha256"] or not files:
        errors.append("Pinned writing subset differs from dependencies.json")
    for policy in POLICIES:
        if not (REPO_ROOT / f"shared/{policy}.md").is_file():
            errors.append(f"Missing shared policy {policy}")


def validate_repo() -> int:
    errors: list[str] = []
    check_dependencies(errors)
    skills = discover_skills()
    if not skills:
        errors.append("No SKILL.md files found under skills/.")

    seen_names: dict[str, Path] = {}
    for sd in skills:
        skill_md = sd / "SKILL.md"
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if not fm:
            errors.append(f"{skill_md}: Missing or malformed YAML frontmatter.")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name or not KEBAB_RE.match(name):
            errors.append(f"{skill_md}: Invalid kebab-case name '{name}'.")
        if not desc:
            errors.append(f"{skill_md}: Missing description in frontmatter.")
        if name in seen_names:
            errors.append(f"Duplicate skill name '{name}' in {sd} and {seen_names[name]}.")
        seen_names[name] = sd

        # Check local markdown links exist
        for match in re.finditer(r"\]\(([^)]+)\)", text):
            target = match.group(1)
            if target.startswith(("http://", "https://", "#")):
                continue
            resolved = sd / target
            if not resolved.exists():
                errors.append(f"{skill_md}: Broken relative link '{target}'.")

    expected = {"bilingual-response-routing", "match-my-writing-style", "first-principles-reviewer",
                "ideation-battle", "experiment-runner", "documentary", "bestpaper-writing",
                "agent-prompt", "project-markdown"}
    if expected != set(seen_names):
        errors.append(f"Unexpected or missing skills: {expected ^ set(seen_names)}")
    policy = REPO_ROOT / "shared/templates/AGENTS.md"
    if policy.exists():
        routing = policy.read_text(encoding="utf8")
        if any(routing.count(f"<!-- research-ctrl:{key} -->") != 1 for key in ("start", "end")):
            errors.append("Missing or duplicated CTRL section markers")
    for folder, names in {
        "evaluation": ("image-compression", "neural-video-coding", "frequency-representation",
                       "generative-modelling", "domain-transfer"),
        "templates": ("AGENTS", "checkpoint", "experiment_decisions", "research_decision",
                      "research_knowledge", "paper_blueprint", "implementation_plan", "task",
                      "experiment_report", "handoff"),
    }.items():
        for name in names:
            path = REPO_ROOT / "shared" / folder / (name + ".md")
            if not path.is_file() or not path.read_text(encoding="utf8").strip():
                errors.append(f"Missing or empty resource: {path}")

    # Check all text files for hardcoded user home paths
    for ext in ("*.md", "*.ps1", "*.sh", "*.py", "*.yml", "*.yaml"):
        for fp in REPO_ROOT.rglob(ext):
            if fp.name == "validate.py" or ".git" in fp.parts:
                continue
            content = fp.read_text(encoding="utf-8", errors="ignore")
            for pat in HARDCODED_PATH_PATTERNS:
                m = pat.search(content)
                if m:
                    errors.append(f"{fp.relative_to(REPO_ROOT)}: Hardcoded path '{m.group(0)}'.")

    print(f"Validated {len(skills)} skill(s): {', '.join(sorted(seen_names))}")
    if errors:
        print(f"\nFAILURES ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("ALL CHECKS PASSED.")
    return 0


def export_flat(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for sd in discover_skills():
        skill_md = sd / "SKILL.md"
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text) or {}
        name = fm.get("name", sd.name)
        parts = [text.rstrip()]
        refs_dir = sd / "references"
        if refs_dir.exists():
            for rf in sorted(refs_dir.glob("*.md")):
                parts.append(f"\n\n---\n\n<!-- Inlined reference: {rf.name} -->\n\n" + rf.read_text(encoding="utf-8").rstrip())
        if name not in ("bilingual-response-routing", "match-my-writing-style"):
            sources = [REPO_ROOT / f"shared/{policy}.md" for policy in POLICIES]
            for folder in ("evaluation", "templates"):
                sources += sorted((REPO_ROOT / "shared" / folder).glob("*.md"))
            if name == "bestpaper-writing":
                sources += [BP / f for f in ("LICENSE", "NOTICE.md", "LICENSE-base-skill")]
                sources += sorted((BP / "references").glob("*.md"))
                pin = json.loads((REPO_ROOT / "dependencies.json").read_text(encoding="utf8"))[name]
                parts.append(f"Adapted subset from {pin['url']} at {pin['revision']}. Local policies take precedence.")
            for source in sources:
                parts.append(f"\n---\n\n## {source.relative_to(REPO_ROOT).as_posix()}\n\n"
                             + source.read_text(encoding="utf8"))
        dest = out_dir / f"{name}.md"
        dest.write_text("\n".join(parts) + "\n", encoding="utf-8")
        print(f"Exported {dest}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate agent-skills repository.")
    parser.add_argument("--export-flat", type=Path, default=None, help="Export flattened single-file skill bundles.")
    args = parser.parse_args()
    rc = validate_repo()
    if rc == 0 and args.export_flat:
        export_flat(args.export_flat)
    return rc


if __name__ == "__main__":
    sys.exit(main())
