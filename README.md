# Three-Tier Design Token Architecture (Primitive, Semantic, Component) (Kiến trúc Design Token 3 tầng (Primitive, Semantic, Component))

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-design-tokens-3tier-system` | **License:** MIT

- **EN:** Designs, structures, and audits a scalable three-tier design token system separating primitive values, semantic intent tokens, and component-scoped bindings for multi-brand and multi-theme UI platforms.
- **VI:** **Kiến trúc Design Token 3 tầng (Primitive, Semantic, Component)** - Thiết kế, cấu trúc và kiểm toán hệ thống Design Token 3 tầng tách bạch giá trị gốc, token ngữ nghĩa và biến gắn theo thành phần cho các nền tảng UI đa thương hiệu, đa giao diện.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Three-Tier Design Token Architecture (Primitive, Semantic, Component)** (**Kiến trúc Design Token 3 tầng (Primitive, Semantic, Component)**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Bootstrapping a new design system or refactoring hardcoded hex colors, pixel sizes, and shadows into a maintainable token pipeline.
- Supporting light/dark mode, high-contrast themes, or multi-brand white-labeling without duplicating component stylesheets.
- Establishing W3C Design Tokens Format Module (DTCG) JSON schemas for Figma Variables sync and Style Dictionary builds.

**Sample Prompts (EN / VI):**
- *"Use `uxd-design-tokens-3tier-system` to execute Three-Tier Design Token Architecture (Primitive, Semantic, Component) for my current project."*
- *"Áp dụng skill `uxd-design-tokens-3tier-system` (Kiến trúc Design Token 3 tầng (Primitive, Semantic, Component)) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Three-Tier Design Token Architecture (Primitive, Semantic, Component)."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Strict unilateral dependency: Component tokens reference Semantic tokens, Semantic tokens reference Primitive tokens, and Primitives never reference anything.
- Name Semantic tokens by UI intent and surface role (e.g., color.bg.surface.elevated, color.text.danger), never by raw hue or visual appearance.
- Keep Component tokens lean and opt-in; only introduce a component-tier token when a component requires an override independent of its semantic role.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Brand & Theme Matrix** | List of supported brands, color modes (light, dark, high-contrast), and density modes. |
| **Target Platforms** | Output targets such as CSS custom properties, Tailwind config, iOS Swift, Android XML, or React Native. |
| **Visual Foundations** | Base color ramps, typographic scales, spacing units, border radii, and elevation shadow definitions. |
| **Figma / Code Tooling** | Token source of truth (Figma Variables, Tokens Studio, or Git JSON) and build tool (Style Dictionary v4+). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Brand & Theme Matrix": "<List of supported brands, color modes (light, da>",
  "Target Platforms": "<Output targets such as CSS custom properties, Ta>",
  "Visual Foundations": "<Base color ramps, typographic scales, spacing un>",
  "Figma / Code Tooling": "<Token source of truth (Figma Variables, Tokens S>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Inventory Existing Values & Define Primitive Palette
  - Audit all existing stylesheets or Figma styles to deduplicate near-identical colors, spacing values, radii, and shadows.
  - Define numbered Primitive scales (e.g., blue.50 through blue.950, space.0 through space.24) with no UI-specific meaning.

### Step 2: Architect Semantic Role Taxonomy
  - Map UI intents across categories: background/surface, text/foreground, border/divider, interactive/accent, and status (success, warning, danger, info).
  - Bind each Semantic token to a Primitive alias per theme mode (e.g., light vs. dark) so components swap themes automatically.

### Step 3: Scope Component-Level Override Tokens
  - Identify components with strict visual contracts (e.g., button.primary.bg, input.border.focus) and map them to Semantic tokens.
  - Document fallback rules so unmapped component properties inherit directly from Semantic defaults.

### Step 4: Configure W3C DTCG JSON & Build Pipeline
  - Author token files using $value, $type, and $description fields compliant with the W3C Design Tokens specification.
  - Configure Style Dictionary transforms to emit CSS variables, TypeScript types, and platform-native artifacts with automated CI validation.

### Step 5: Validate Contrast, Circular References, and Parity
  - Run automated checks to detect broken alias paths, circular references, and missing mode keys across themes.
  - Verify foreground-on-background semantic pairs meet WCAG/APCA contrast thresholds in every supported theme.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Naming Convention: {tier/category}.{property/role}.{variant}.{state} (e.g., color.text.primary, color.bg.interactive.hover).
- Dependency Rule: Primitive -> Semantic -> Component. Reverse or cross-tier skipping (Component -> Primitive) is forbidden.
- Mode Parity Rule: Every Semantic token defined in light mode must have an explicit counterpart in dark and high-contrast modes.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Naming semantic tokens after colors (e.g., color.bg.blue) which breaks as soon as a brand or theme changes hue.
- [!] Creating hundreds of redundant component tokens for every CSS property, turning simple updates into multi-file maintenance.
- [!] Allowing engineers to reference primitive tokens directly in feature CSS, bypassing theme switching.

### Verification Checklist
- [ ] W3C DTCG-compliant JSON token files organized into primitive, semantic, and component layers.
- [ ] Style Dictionary build configuration outputting CSS custom properties and typed JS/TS constants.
- [ ] Token naming specification and contribution guide for designers and frontend engineers.
- [ ] Automated CI check verifying zero broken aliases, zero primitive leaks, and full theme-mode parity.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-design-tokens-3tier-system.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-design-tokens-3tier-system` (Windows) or `~/.gemini/config/plugins/uxd-design-tokens-3tier-system` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-design-tokens-3tier-system/` into `.agents/skills/uxd-design-tokens-3tier-system` or `.claude/skills/uxd-design-tokens-3tier-system`.

### Repository Layout / Cấu trúc tệp
```text
uxd-design-tokens-3tier-system/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-design-tokens-3tier-system/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
