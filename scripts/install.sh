#!/usr/bin/env bash
set -euo pipefail

PROFILE="linux-research"
DRY_RUN=0
TARGETS=("codex" "antigravity")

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
  all) SKILL_GROUPS=("00-core" "01-ideation-battle" "02-experiment-runner" "03-documentary") ;;
  linux-research) SKILL_GROUPS=("00-core" "01-ideation-battle" "02-experiment-runner" "03-documentary") ;;
  minimal) SKILL_GROUPS=("00-core" "01-ideation-battle" "02-experiment-runner") ;;
  *) echo "Unknown profile: $PROFILE"; exit 1 ;;
esac

target_path() {
  case "$1" in
    codex) echo "${CODEX_HOME:-$HOME/.codex}/skills" ;;
    antigravity) echo "${ANTIGRAVITY_CONFIG_HOME:-$HOME/.gemini/config}/skills" ;;
    gemini) echo "$HOME/.gemini/skills" ;;
    agents) echo "$HOME/.agents/skills" ;;
    *) echo "" ;;
  esac
}

SKILL_DIRS=()
for grp in "${SKILL_GROUPS[@]}"; do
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

if [[ "$PROFILE" != minimal ]]; then
  SKILL_DIRS+=("$SKILLS_ROOT/bestpaper-writing")
fi
SKILL_DIRS+=("$SKILLS_ROOT/agent-prompt" "$SKILLS_ROOT/project-markdown")
expected=9
if [[ "$PROFILE" == minimal ]]; then expected=7; fi
if [[ ${#SKILL_DIRS[@]} -ne $expected ]]; then
  echo "Incomplete profile" >&2
  exit 1
fi
if [[ " ${TARGETS[*]} " == *" agents "* && ${#TARGETS[@]} -gt 1 ]]; then
  echo "Choose a shared agents root or dedicated host roots" >&2
  exit 1
fi
echo "Found ${#SKILL_DIRS[@]} skill(s) for profile '$PROFILE'."

# Discover all conflicts before creating any link.
for t in "${TARGETS[@]}"; do
  base="$(target_path "$t")"
  [[ -n "$base" ]] || { echo "Unknown target $t" >&2; exit 1; }
  if [[ -e "$base" && ! -d "$base" ]]; then echo "Invalid root $base" >&2; exit 1; fi
  for sd in "${SKILL_DIRS[@]}"; do
    [[ -f "$sd/SKILL.md" ]] || { echo "Missing SKILL.md in $sd" >&2; exit 1; }
    name="$(basename "$sd")"
    aliases=(agents)
    if [[ "$t" == agents ]]; then aliases=(codex gemini antigravity); fi
    for other in "${aliases[@]}"; do
      alt="$(target_path "$other")/$name"
      if [[ -e "$alt" || -L "$alt" ]]; then echo "Duplicate discovery risk at $alt" >&2; exit 1; fi
    done
    link="$base/$name"
    if [[ -L "$link" && "$link" -ef "$sd" ]]; then continue; fi
    if [[ -L "$link" || -e "$link" ]]; then echo "Conflict at $link" >&2; exit 1; fi
  done
done

for t in "${TARGETS[@]}"; do
  base="$(target_path "$t")"
  if [[ "$DRY_RUN" -eq 0 ]]; then mkdir -p "$base"; fi
  for sd in "${SKILL_DIRS[@]}"; do
    link="$base/$(basename "$sd")"
    if [[ -L "$link" && "$link" -ef "$sd" ]]; then
      echo "  [KEEP] $link"
    elif [[ "$DRY_RUN" -eq 1 ]]; then
      echo "  [DRY-RUN] $link -> $sd"
    else
      ln -s "$sd" "$link"
      echo "  [LINKED] $link -> $sd"
    fi
  done
done
