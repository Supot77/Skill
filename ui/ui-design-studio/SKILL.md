---
name: ui-design-studio
description: "Unified UI/UX design, component craft, design-intelligence, and anti-slop polish skill. Makes non-AI, deslopped UI the highest priority for every screen—both new builds (hallmark + ui-ux-pro-max + interface-kit + ui-styling + frontend-design) and redesigns/cleanups (unslop + Transform divergence gate). Use when building, redesigning, reviewing, or cleaning up any web/app UI, landing page, dashboard, form, table, chart, or UI copy."
---

# UI Design Studio

Unified skill combining six specialized UI/UX skills into two workflows (**Build New UI** and **Redesign / Anti-Slop Transformation**) under **one top priority: never ship AI-looking UI.**

## Top Priority: Non-Negotiable Anti-Slop Gate (Always Active)

Apply this section to **every** UI you build, edit, review, or clean up—Mode A and Mode B alike. If a project's own explicit design rules conflict, follow the project; otherwise, anti-slop rules override convenience and safe defaults every single time.

> **Avoid both 1st-order slop AND 2nd-order AI defaults:** Stripping purple glows/emojis must **not** collapse into sterile Inter+grey, warm-cream `#F4F1EA` + terracotta `#D97757`, near-black + acid-green, or hairline broadsheet clones. Restraint is the floor; distinctive, product-grounded identity is the bar.

### 1. Copy & Form Hygiene
- Show each fact **once** per page; delete any text the user does not need in order to act.
- HTML inputs get **1 label only**—no helper sublabel beneath inputs except when showing an error.
- Move helpful secondary explanations into tooltips instead of inline walls of text or sublabels.
- Write plain, literal copy. No slogans, cute headings, or `"X, not Y"` phrasing; buttons name the exact action (`"Create X"`, not `"Submit"`).
- No eyebrow labels, zero-padded numbering (`01`, `02`), all-caps labels, or decorative characters (`¶`, `§`).
- Never join unrelated words with separator characters (`word · word`, `a | b`)—use layout/spacing instead.
- Never invent placeholder metrics or stats (`"6,545+ happy customers"`, `"7x faster"`); show real data or actual product UI.

### 2. Visual Restraint: Borders, Badges & Empty States
- Use the **fewest borders possible**, never nest borders or cards, and **never use a colored left border as an accent**.
- Use a **badge only for an exception** the user must notice—never for default states or plain metadata.
- Use color only for meaning (plus brand identity); build hierarchy with type size, weight, and spacing first.
- No glows, purple-to-blue gradients, pulsing/decorative dots, sparkle icons (`IconSparkles`), or emojis as UI/nav icons.
- Hide sections that do not apply. Show an empty state with a CTA only when the user can add missing data (and explain what they will get from the feature). *Exception:* upsell, cross-sell, and locked-feature UI may use color, repeat a CTA, and stay visible.

### 3. Behavior, Consistency & Zero Layout Shift
- Make the **full row clickable**, with a cue visible **before** hover.
- Store **tabs and filters in the URL** so views are shareable and survive refresh.
- **One filled primary button per view**; **never nest modals** (use a different pattern instead).
- Use **one layout-matched skeleton** while loading—never chain skeletons or flash an empty state before data arrives.
- Reserve space for loading, hover, and selected states; **never change `font-weight` on selection** (prevents layout shift).
- Use `monospace` **only** for literal machine text (code, commands, IDs); dropdowns and menu options use the body font.

### 4. Critique, Delete & Clean Up
- Before handing off any UI, **critique your own screen and delete more** (unneeded labels, borders, pills, KPI tiles, and chrome).
- When removing UI elements, **delete the obsolete plumbing and zombie code** left behind.

## Choose Your Mode

### Mode A: Build New UI (`hallmark` + `ui-ux-pro-max` + `interface-kit` + `ui-styling` + `frontend-design`)
1. **Pick Direction & Tokens first:** Search curated styles, palettes, font pairings, and UX rules in `modules/ui-ux-pro-max/` (`data/` & `scripts/`) and establish CSS variables at `:root` (no hardcoded magic colors/fonts). Commit to a product-specific palette and font pairing before writing markup.
2. **Apply Hallmark's Non-Negotiable Floor** (in addition to the Top Priority section above; full gates in `modules/hallmark/references/gates.md`):
   - All colors and fonts go through `:root` tokens.
   - Never `transition: all`; never animate `width`, `height`, `top`, or `left`.
   - `overflow-x: clip` on `html` and `body` (never `100vw`).
   - `minmax(0, 1fr)` on image-bearing grid tracks; `overflow-wrap: break-word; min-width: 0` on display heads.
   - `:focus-visible` on every interactive element; `prefers-reduced-motion: reduce` fallback on animations.
   - Hero headline, one sentence, and primary CTA visible at `1280×800` without scrolling.
3. **Component, Stack & Accessibility Craft:** Check `references/frontend-ecosystem-stack.md` (project `package.json` first, `shadcn/ui` umbrella rules, and live `llms.txt`/docs links for Motion, Magic UI, Recharts, dnd kit, etc.), and follow `modules/interface-kit/SKILL.md` and `modules/ui-styling/SKILL.md` (shadcn/ui + Tailwind v4 patterns, semantic contrast, keyboard navigation).
4. **Anti-Slop Audit & Lint before handoff:** Re-check the screen against the Top Priority section above (delete what isn't needed). If Node is available, run `node modules/hallmark/scripts/sloplint.mjs <output> --render` and fix every `FAIL`.

### Mode B: Redesign / Anti-Slop Transformation (`unslop` + `frontend-design` + `ui-ux-pro-max`)
Use when cleaning up vibecoded or AI-looking UIs (glows, gradient text, emoji badges, `"New ✨"` pills, uppercase tracked labels, identical rounded card grids, uneven spacing).

> **Why `unslop` alone feels timid:** `unslop` defaults to preserving existing layout, section order, and palette—which can turn purple-gradient slop into a sterile grey template. Pair `unslop` (strips defects) with `frontend-design` + `ui-ux-pro-max` (injects unmistakable identity).

1. **Pick Intensity (Default = Transform):**
   - **Polish (only if explicitly asked to keep layout / tweak lightly):** Keep skeleton & palette; apply the Top Priority rules to fix spacing, contrast, borders, icons, behavior, and copy.
   - **Transform (default for "unslop / แก้ slop / redesign / ทำให้ต่างชัด"):** Explicitly break free from the old layout skeleton while preserving real product features, routes, and facts. For major overhauls, propose 2–3 structurally distinct visual/interactive directions (or HTML concepts) before editing the whole codebase.
2. **Capture & Audit:** Render the current screen (`before` screenshot or `node modules/unslop/scripts/snapshot.mjs <url> unslop/original.html`), list concrete slop signs from `modules/unslop/references/signs.md` **and** every violation of the Top Priority rules above, plus 2nd-order AI defaults from `modules/frontend-design/SKILL.md`.
3. **Commit to a New Direction — Change at Least 4 of 5 Axes (Transform Mode):**
   - **Silhouette & Layout Architecture:** Restructure container rhythm and composition (e.g., centered card-stack → asymmetric split, open editorial canvas, or focused workbench shell). Never keep the same repetitive box grid.
   - **Color World & Polarity:** Build a deliberate palette grounded in the product's physical world; consider flipping light ↔ dark or shifting neutral tint meaningfully.
   - **Typography Personality:** Replace unchosen defaults with an intentional font pairing from `modules/ui-ux-pro-max/` (matching Thai-native pairings for Thai copy) and decisive scale contrast—never relying on `800`/`900` weight or single-italic-word clichés.
   - **One Focal Visual Moment:** Replace scattered glows/blobs/emoji cards with **one memorable centerpiece** (live interactive preview, crisp data visual, bespoke SVG/canvas scene, or scene-based hero) while keeping chrome quiet.
   - **Copy & Signature Detail:** Strip hype/generic phrasing into crisp product-specific voice and introduce one restrained signature detail belonging only to this product.
4. **Execute in 9 Passes (in order):**
   `Spacing -> Copy -> Typography -> Color -> Layout -> Icons -> Details -> Visuals -> Motion`
5. **Before/After Divergence Gate (Non-Negotiable):**
   - Render the `after` screenshot and compare side-by-side with `before`.
   - **Squint test (50% zoom):** If the redesigned screen still reads as "the same template with cleaner spacing/colors," **do not ship**—push layout silhouette, type scale, color polarity, or focal centerpiece further, then re-render.
   - Delete any zombie code / unused plumbing left over from removed UI, then run `node modules/hallmark/scripts/sloplint.mjs <output> --render` when Node is available and fix every `FAIL`.

## Bundled Modules & References
- `references/frontend-ecosystem-stack.md` — Selection matrix, `shadcn/ui` umbrella rules, project-first lookup, Web Animation / 2D Canvas / 3D engines (`Anime.js`, `Lottie`, `Konva`, `Two.js`, `Proton`, `Three.js`, `Babylon.js`, `LUME`, `gifenc`), and live `llms.txt`/docs endpoints
- `modules/hallmark/` — New-page quality floor, `references/gates.md`, `scripts/sloplint.mjs`
- `modules/unslop/` — 9-pass redesign workflow, `references/signs.md`, `references/visuals.md`, `scripts/snapshot.mjs`
- `modules/ui-ux-pro-max/` — Searchable database of styles, palettes, font pairings, UX guidelines (`data/`, `scripts/`)
- `modules/interface-kit/` — Accessibility, motion, spatial design, component craft (`references/`)
- `modules/ui-styling/` — shadcn/ui, Tailwind CSS, canvas styling (`references/`, `scripts/`)
- `modules/frontend-design/` — High-craft distinctive aesthetic direction

## Field-Tested Mobile & Live-State UI Patterns
- **Keyboard-Open Mobile Budget (`390×500`):** Never rely solely on `390×844` tall mobile viewports when forms or sticky bottom docks exist. Verify `submitTop >= stageBottom` at `390×500`, place transient alerts in `position: fixed` toasts clearing `.site-header` (`top >= headerBottom`), and order secondary in-flow notices *below* the sticky dock so nothing clips behind it.
- **Zero-Scroll Multi-Actor Overview:** When tracking 4–8 active participants/turns on mobile, use a compact adaptive grid (`cols-2`/`cols-3`/`cols-4`) instead of a horizontal scroll strip.
- **Multi-Channel State Separation:** Give active turn, waiting, urgent (`<=5s`), paused/review, eliminated, and victory distinct non-ambiguous color tokens across the focal stage, input dock, list badges, result cards, `<title>`, and optional muteable audio/haptic cues. Replace unusable inputs for eliminated/read-only actors with a clear status banner rather than a greyed-out "waiting" input.
- **CSS Render Safeguards:** Start re-mount swap `@keyframes` at `opacity >= 0.85` (never `opacity: 0`) to prevent blank flashes during rapid state flips, and enable `flex-wrap: wrap` with wrapping badges (`white-space: normal`) inside narrow `390px` card headers so Thai headings never stack awkwardly.
- **Concept-First Redesigns:** For major mobile/layout overhauls, present 2–3 distinct visual/interactive HTML concepts before committing full codebase changes.
