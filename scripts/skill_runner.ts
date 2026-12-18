import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
