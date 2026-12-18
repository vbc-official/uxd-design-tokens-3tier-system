---
name: uxd-design-tokens-3tier-system
description: >-
  Use when: Bootstrapping a new design system or refactoring hardcoded hex colors, pixel sizes, and shadows into a maintainable token pipeline. Designs, structures, and audits a scalable three-tier design token system separating primitive values, semantic intent tokens, and component-scoped bindings for multi-brand and multi-theme UI platforms. Produces: W3C DTCG-compliant JSON token files organized into primitive, semantic, and component layers. | Kích hoạt khi cần: Kiến trúc Design Token 3 tầng (Primitive, Semantic, Component) - Thiết kế, cấu trúc và kiểm toán hệ thống Design Token 3 tầng tách bạch giá trị gốc, token ngữ nghĩa và biến gắn theo thành phần cho các nền tảng UI đa thương hiệu, đa giao diện..
---

# Three-Tier Design Token Architecture (Primitive, Semantic, Component) (Kiến trúc Design Token 3 tầng (Primitive, Semantic, Component))

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-design-tokens-3tier-system`
> **VI Summary:** Thiết kế, cấu trúc và kiểm toán hệ thống Design Token 3 tầng tách bạch giá trị gốc, token ngữ nghĩa và biến gắn theo thành phần cho các nền tảng UI đa thương hiệu, đa giao diện.

## 1. When to Use / Khi nào kích hoạt
- Bootstrapping a new design system or refactoring hardcoded hex colors, pixel sizes, and shadows into a maintainable token pipeline.
- Supporting light/dark mode, high-contrast themes, or multi-brand white-labeling without duplicating component stylesheets.
- Establishing W3C Design Tokens Format Module (DTCG) JSON schemas for Figma Variables sync and Style Dictionary builds.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Strict unilateral dependency: Component tokens reference Semantic tokens, Semantic tokens reference Primitive tokens, and Primitives never reference anything.
- Name Semantic tokens by UI intent and surface role (e.g., color.bg.surface.elevated, color.text.danger), never by raw hue or visual appearance.
- Keep Component tokens lean and opt-in; only introduce a component-tier token when a component requires an override independent of its semantic role.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Brand & Theme Matrix** | List of supported brands, color modes (light, dark, high-contrast), and density modes. |
| **Target Platforms** | Output targets such as CSS custom properties, Tailwind config, iOS Swift, Android XML, or React Native. |
| **Visual Foundations** | Base color ramps, typographic scales, spacing units, border radii, and elevation shadow definitions. |
| **Figma / Code Tooling** | Token source of truth (Figma Variables, Tokens Studio, or Git JSON) and build tool (Style Dictionary v4+). |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Naming Convention: {tier/category}.{property/role}.{variant}.{state} (e.g., color.text.primary, color.bg.interactive.hover).
- Dependency Rule: Primitive -> Semantic -> Component. Reverse or cross-tier skipping (Component -> Primitive) is forbidden.
- Mode Parity Rule: Every Semantic token defined in light mode must have an explicit counterpart in dark and high-contrast modes.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Naming semantic tokens after colors (e.g., color.bg.blue) which breaks as soon as a brand or theme changes hue.
- [!] Creating hundreds of redundant component tokens for every CSS property, turning simple updates into multi-file maintenance.
- [!] Allowing engineers to reference primitive tokens directly in feature CSS, bypassing theme switching.

### Verification Checklist
- [ ] W3C DTCG-compliant JSON token files organized into primitive, semantic, and component layers.
- [ ] Style Dictionary build configuration outputting CSS custom properties and typed JS/TS constants.
- [ ] Token naming specification and contribution guide for designers and frontend engineers.
- [ ] Automated CI check verifying zero broken aliases, zero primitive leaks, and full theme-mode parity.
