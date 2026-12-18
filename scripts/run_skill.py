#!/usr/bin/env python3
"""Python runner and input validator for uxd-design-tokens-3tier-system."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "276",
  "slug": "uxd-design-tokens-3tier-system",
  "title": "Three-Tier Design Token Architecture (Primitive, Semantic, Component)",
  "description": "Designs, structures, and audits a scalable three-tier design token system separating primitive values, semantic intent tokens, and component-scoped bindings for multi-brand and multi-theme UI platforms.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Brand & Theme Matrix",
      "detail": "List of supported brands, color modes (light, dark, high-contrast), and density modes."
    },
    {
      "field": "Target Platforms",
      "detail": "Output targets such as CSS custom properties, Tailwind config, iOS Swift, Android XML, or React Native."
    },
    {
      "field": "Visual Foundations",
      "detail": "Base color ramps, typographic scales, spacing units, border radii, and elevation shadow definitions."
    },
    {
      "field": "Figma / Code Tooling",
      "detail": "Token source of truth (Figma Variables, Tokens Studio, or Git JSON) and build tool (Style Dictionary v4+)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Inventory Existing Values & Define Primitive Palette",
      "actions": [
        "Audit all existing stylesheets or Figma styles to deduplicate near-identical colors, spacing values, radii, and shadows.",
        "Define numbered Primitive scales (e.g., blue.50 through blue.950, space.0 through space.24) with no UI-specific meaning."
      ]
    },
    {
      "stepTitle": "Architect Semantic Role Taxonomy",
      "actions": [
        "Map UI intents across categories: background/surface, text/foreground, border/divider, interactive/accent, and status (success, warning, danger, info).",
        "Bind each Semantic token to a Primitive alias per theme mode (e.g., light vs. dark) so components swap themes automatically."
      ]
    },
    {
      "stepTitle": "Scope Component-Level Override Tokens",
      "actions": [
        "Identify components with strict visual contracts (e.g., button.primary.bg, input.border.focus) and map them to Semantic tokens.",
        "Document fallback rules so unmapped component properties inherit directly from Semantic defaults."
      ]
    },
    {
      "stepTitle": "Configure W3C DTCG JSON & Build Pipeline",
      "actions": [
        "Author token files using $value, $type, and $description fields compliant with the W3C Design Tokens specification.",
        "Configure Style Dictionary transforms to emit CSS variables, TypeScript types, and platform-native artifacts with automated CI validation."
      ]
    },
    {
      "stepTitle": "Validate Contrast, Circular References, and Parity",
      "actions": [
        "Run automated checks to detect broken alias paths, circular references, and missing mode keys across themes.",
        "Verify foreground-on-background semantic pairs meet WCAG/APCA contrast thresholds in every supported theme."
      ]
    }
  ],
  "rules": [
    "Naming Convention: {tier/category}.{property/role}.{variant}.{state} (e.g., color.text.primary, color.bg.interactive.hover).",
    "Dependency Rule: Primitive -> Semantic -> Component. Reverse or cross-tier skipping (Component -> Primitive) is forbidden.",
    "Mode Parity Rule: Every Semantic token defined in light mode must have an explicit counterpart in dark and high-contrast modes."
  ],
  "pitfalls": [
    "Naming semantic tokens after colors (e.g., color.bg.blue) which breaks as soon as a brand or theme changes hue.",
    "Creating hundreds of redundant component tokens for every CSS property, turning simple updates into multi-file maintenance.",
    "Allowing engineers to reference primitive tokens directly in feature CSS, bypassing theme switching."
  ],
  "checklist": [
    "W3C DTCG-compliant JSON token files organized into primitive, semantic, and component layers.",
    "Style Dictionary build configuration outputting CSS custom properties and typed JS/TS constants.",
    "Token naming specification and contribution guide for designers and frontend engineers.",
    "Automated CI check verifying zero broken aliases, zero primitive leaks, and full theme-mode parity."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
