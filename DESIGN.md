# DESIGN.md — Format I Lucid (mincherlai.github.io)

Working copy for branch `redesign/lucid-origins` (local only; not pushed).
Canonical visual contract for all HTML/CSS on this site.

## 1. Visual Theme & Atmosphere

- Tone: restrained top-tier scientist homepage — editorial, quiet, high trust.
- Surface: pure white paper throughout. No cream, beige, ivory plates, dark coal plates, or night-scheme overrides for the default Lucid delivery.
- Accent discipline: one Deep Teal point color. At most one primary CTA / accent action per viewport.
- Imagery: no dark neon 3D / generative hero art. Prefer thin-line scientific SVG diagrams on white.
- Motion: short, purposeful fades only (`opacity` + `transform`). Respect `prefers-reduced-motion: reduce`.
- Content honesty: verified papers, people, and lab facts only. No invented portraits, names, or infrastructure.

## 2. Color Palette & Roles

| Token | Hex | Role |
| --- | --- | --- |
| Paper | `#FFFFFF` | Page and every section background |
| Title ink | `#1A1A1A` | Headings, primary titles |
| Body ink | `#2E2E2E` | Body copy |
| Subtitle | `#555555` | Secondary lines, ledes |
| Meta | `#7A7A7A` | Captions, footer, labels |
| Point | `#0E5A50` | Deep Teal — section axis, single CTA, key diagram arrows |
| Hairline | `#E5E5E5` | Card / lookbook outlines (replaces heavy shadows) |
| Soft line | `#D9D9D9` | Dividers |

Rules:
- Essays left rule and all former gold/olive accents map to `#0E5A50`.
- Do not introduce secondary brand colors, gradients, or neon glows.
- Maintain WCAG AA contrast for text on white.

## 3. Typography Rules

- Display / headings: `Georgia, 'Times New Roman', serif`
  - Tracking: `-0.02em` to `-0.04em`
  - Line-height: `1.15–1.3`
- Body / UI: clean sans (`Calibri, 'Segoe UI', Inter, system-ui, sans-serif`)
  - English measure: `≤ 65ch`
  - Korean measure: about `30–45` characters per line
  - Korean line-height: `1.6`
  - Korean wrapping: `word-break: keep-all`
- Labels and table headers: Sentence case. Avoid decorative ALL-CAPS kickers and pill badges.
- Scientific notation in real HTML:
  - Subscripts: `MAPbI<sub>3</sub>`, `MA<sub>3</sub>Sb<sub>2</sub>I<sub>9</sub>`
  - Superscripts: `Pb<sup>2+</sup>`, `I<sup>−</sup>`
  - Orbitals: `6<em>s</em><sup>2</sup>`

## 4. Component Stylings

- **Nav**: white bar, hairline bottom, one teal text CTA maximum.
- **Hero**: lab name + Origins subtitle + approved tagline. Stats become a single quiet meta line (not a 4-column giant number bar).
- **Section headers**: number + Sentence-case title; no pill badges; teal vertical axis only.
- **Research pillars**: white cards / rows with thin-line SVG diagrams (no neon webp plates).
- **Lookbook**: white faces, `1px solid #E5E5E5`, no heavy drop shadow. Keep ORCID control above turning pages (`z-index` / padding clearance).
- **Publications Dual View**: tabs — `Editorial Lookbook` | `Complete Archive (74)`. Archive uses existing `data/publications.json` + `data/themes.json` only.
- **News cards**: light hairline separation; reveal animation must reach full opacity.
- **Essays**: white background; teal left axis; catalog as readable rows / mobile card stack.
- **Join Us**: independent block for language, methods already stated on-site, and inquiry checklist. No invented facilities.
- **Buttons**: outline dark or single filled teal primary. No gradients.

## 5. Layout Principles

- Vertical rhythm: desktop section padding `80–120px`; mobile `56–72px`.
- Group spacing inside a section ≈ half (or less) of the gap between sections.
- Align to 2–3 vertical axes (content column ~1160px, teal rule, nav).
- Three visual hierarchy levels per screen: title → body → meta.
- Mobile `< 768px`: lookbook and multi-column essay tables collapse to single-column stacks.
- Zero horizontal overflow; no overlapping nav / ORCID / page-turn corners.
- Approved English Origins copy is canonical — do not decorate with AI-tell rhetoric.

### Origins causal chain (layout emphasis, not new marketing copy)

`SVE × Synchrotron PES × THz-TDS × Theory → Physical Discriminator → Design Rule & Non-Contact Metrology`

Keep already-approved hero tagline, research vision, and pillar sentences unless the owner re-approves replacements.
