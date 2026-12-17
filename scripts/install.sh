#!/usr/bin/env bash
set -euo pipefail

PROFILE="linux-research"
DRY_RUN=0
TARGETS=("codex" "antigravity" "agents")

while [[ $# -gt 0 ]]; do
  case "$1" in
    --profile) PROFILE="$2"; shift 2 ;;
    --targets) IFS=',' read -r -a TARGETS <<< "$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILLS_ROOT="$REPO_ROOT/skills"

case "$PROFILE" in
  all) GROUPS=("00-core" "01-ideation-battle" "02-experiment-runner" "03-documentary") ;;
  linux-research) GROUPS=("00-core" "01-ideation-battle" "02-experiment-runner" "03-documentary") ;;
  minimal) GROUPS=("00-core" "01-ideation-battle" "02-experiment-runner") ;;
  *) echo "Unknown profile: $PROFILE"; exit 1 ;;
esac

target_path() {
  case "$1" in
    codex) echo "$HOME/.codex/skills" ;;
    antigravity) echo "$HOME/.gemini/antigravity/skills" ;;
    agents) echo "$HOME/.agents/skills" ;;
    *) echo "" ;;
  esac
}

SKILL_DIRS=()
for grp in "${GROUPS[@]}"; do
  grp_path="$SKILLS_ROOT/$grp"
  [[ -d "$grp_path" ]] || continue
  if [[ -f "$grp_path/SKILL.md" ]]; then
    SKILL_DIRS+=("$grp_path")
  else
    for sub in "$grp_path"/*; do
      [[ -d "$sub" && -f "$sub/SKILL.md" ]] && SKILL_DIRS+=("$sub")
    done
  fi
done

echo "Found ${#SKILL_DIRS[@]} skill(s) for profile '$PROFILE'."

for t in "${TARGETS[@]}"; do
  dest_base="$(target_path "$t")"
  [[ -n "$dest_base" ]] || { echo "Warning: unknown target '$t', skipping."; continue; }
  echo ""
  echo "Target: $t -> $dest_base"
  [[ "$DRY_RUN" -eq 0 ]] && mkdir -p "$dest_base"
  for sd in "${SKILL_DIRS[@]}"; do
    name="$(basename "$sd")"
    link_path="$dest_base/$name"
    if [[ "$DRY_RUN" -eq 1 ]]; then
      echo "  [DRY-RUN] LN -S $link_path -> $sd"
      continue
    fi
    if [[ -L "$link_path" ]]; then
      rm "$link_path"
    elif [[ -e "$link_path" ]]; then
      backup="${link_path}.bak.$(date +%Y%m%d%H%M%S)"
      mv "$link_path" "$backup"
      echo "  [BACKUP] Moved existing folder to $backup"
    fi
    ln -s "$sd" "$link_path"
    echo "  [LINKED] $name -> $sd"
  done
done

echo ""
echo "Done. Run 'git pull' inside $REPO_ROOT to update all linked agents."
