#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="276"
SKILL_SLUG="uxd-design-tokens-3tier-system"
REPO_URL="https://github.com/vbc-official/uxd-design-tokens-3tier-system.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Brand & Theme Matrix" "List of supported brands, color modes (light, dark, high-contrast), and density modes."
  printf '  - %s: %s\n' "Target Platforms" "Output targets such as CSS custom properties, Tailwind config, iOS Swift, Android XML, or React Native."
  printf '  - %s: %s\n' "Visual Foundations" "Base color ramps, typographic scales, spacing units, border radii, and elevation shadow definitions."
  printf '  - %s: %s\n' "Figma / Code Tooling" "Token source of truth (Figma Variables, Tokens Studio, or Git JSON) and build tool (Style Dictionary v4+)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] W3C DTCG-compliant JSON token files organized into primitive, semantic, and component layers."
  printf '%s\n' "2. [ ] Style Dictionary build configuration outputting CSS custom properties and typed JS/TS constants."
  printf '%s\n' "3. [ ] Token naming specification and contribution guide for designers and frontend engineers."
  printf '%s\n' "4. [ ] Automated CI check verifying zero broken aliases, zero primitive leaks, and full theme-mode parity."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
