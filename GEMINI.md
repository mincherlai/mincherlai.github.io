# mincherlai.github.io — Homepage Management Rules (Prof. Min-Cherl Jung)

Canonical project rules for managing the personal, non-commercial academic homepage of Dr. Min-Cherl Jung (`Innovation Lab for Halide Perovskite Materials`, GIFT, Shanghai Jiao Tong University).

## 1. Repository, Sync & Publishing Workflow
- **GitHub repository**: `mincherlai/mincherlai.github.io` (`main` branch, GitHub Pages)
- **Live URLs**: `https://mincherlai.github.io/` (`index.html`, EN) and `https://mincherlai.github.io/ko.html` (`ko.html`, KR) — ALWAYS update both files symmetrically.
- **Sync first**: Before editing, always run `git pull origin main`.
- **Approval-gated publishing**:
  - Before publishing, describe the proposed change to the owner in **Korean** (include desktop/mobile screenshots whenever the change is visual).
  - Once the owner approves, publish it to the live site immediately: push a feature branch, open a PR, mark it ready, and merge it into `main` yourself. Do not ask the owner to visit or click anything on GitHub.
  - After merging to `main`, verify `200 OK` on `https://mincherlai.github.io/`, `https://mincherlai.github.io/ko.html`, and any newly uploaded assets.

## 2. Google Drive Source Assets
- **Portfolio folder** (`Homepage_Science_Essays_2026`): Drive ID `10731-FhICPuSCjDhp7AAbNMIly2l0wiD`
- **10-Essay master manuscript** (`2026-12-13_Homepage_Science_Essays_10_Master_EN_KR.md`): Drive ID `1dxsMZbQIdTCEm6JCtSgWtgx4PFnPNgAVkwCG9p4hmmk`
- **20 Illustrations folder** (`Images`): Drive ID `1nUMxqEn9tlmOGAgSX0-2YiiSO50XPzF0`

## 3. Strict Pre-Publication Embargo Policy (NON-NEGOTIABLE)
- **NEVER** display `Submitted`, `Under Review`, `Accepted`, `In Press`, or unpublished target journal names anywhere in `index.html`, `ko.html`, Hero, Cover Story, News, Archive, Essays, or image filenames.
- For unpublished manuscripts, cite **ONLY** public `arXiv` IDs and year (e.g., `Preprint arXiv:2608.28104 (2026)`, `Preprint arXiv:2610.17809 (2026)`).

## 4. Mandatory Primary-Source First-Author Verification
- **NEVER** assume `M.-C. Jung et al.` from draft notes — Prof. Jung is often the corresponding author while a student or collaborator is the first author.
- Before publishing any essay or publication entry, verify the exact first author directly from the published DOI (Crossref / publisher / `data/publications.json`) or arXiv page (e.g., `arXiv:2608.28104` → `Y. M. Lee et al.`; `arXiv:2610.17809` → `I. Maeng et al.`; `10.1039/d6nr02988d` → `J. I. J. Choi et al.`).

## 5. Format I (Lucid) Visual, HTML & Performance Standards
- **Palette**: Pure white `#FFFFFF` canvas across all sections; single Deep Teal `#0E5A50` accent and left vertical guide line; `#1A1A1A` primary ink; `#666666` muted text (WCAG AA contrast >= 4.5:1). See `DESIGN.md` for full visual contract.
- **Scientific illustrations**: Minimalist architectural charcoal ink + `#0E5A50` on pure `#FFFFFF` with **ZERO embedded text/labels** (for seamless EN/KR reuse).
- **`05 Scientific Essays` markup & asset rules**:
  - Insert each newly published essay at the **top** of `.essay-list` in both `index.html` and `ko.html`.
  - **Cover thumbnail (4:3)**: `assets/images/<cover>.jpg` — optimize to `384×288` progressive JPEG (quality ~84), rendered at `96×72` with `width="96" height="72" loading="lazy" decoding="async"`.
  - **Mid-essay figure (16:9)**: `assets/images/<figure>.jpg` after Paragraph 3 — optimize to `1488×837` progressive JPEG (quality ~85), rendered at `max-width: 744px`, `#FFFFFF` background, no shadow/border, `loading="lazy" decoding="async"`.
  - Enforce real HTML scientific notation: chemical subscripts (`<sub>`), ionic superscripts (`<sup>`), orbital italics (`<em>s</em>`), and Korean `word-break: keep-all`.
  - Preserve canonical lab name (`Innovation Lab for Halide Perovskite Materials`) and `02 What We Study` pillar order:
    1. `Soft Anharmonic Lattice & Polaron Physics`
    2. `Defect- and Interface-Created Phonons for Non-Contact THz Metrology`
    3. `Atomic-Scale Operando Surface & Interface Dynamics`
- **Data pipeline (`scripts/fetch_data.py`)**: Keep mis-linked non-author DOIs excluded via `SKIP_DOIS` (`10.1140/epjb/e2008-00396-1`), preserve `P3 polymer` without subscripting, and keep Lookbook pagination & TOC targets dynamically computed.

## 6. Weekly Scientific Essay Queue (Remaining 7 of 10)
- **Published (3)**:
  - Essay 01 (`Softness Is Not Fragility`, 2026-12-13, `Y. M. Lee et al.`)
  - Essay 06 (`A Single Breath of Humidity`, 2026-12-18, `J. I. J. Choi et al.`)
  - Essay 02 (`Watching a Polaron Form`, 2026-12-22, `I. Maeng et al.` / `Y. M. Lee et al.`)
- **Remaining queue (publish 1 per week on Mondays, sequentially)**:

| Order | Title (EN / KR) | Images (`assets/images/`) | Primary Sources (Re-verify 1st author before publishing) |
| --- | --- | --- | --- |
| Essay 03 | Listening to Imperfections Without Touching Them / 만지지 않고 결함의 목소리를 듣다 | `essay-03-thz-fingerprint-cover.jpg`, `essay-03-thz-fingerprint-figure.jpg` | `10.3390/nano16171072`, `10.1016/j.mtphys.2022.100960` |
| Essay 04 | The Secret Life of a Grain Boundary / 결정립계의 숨겨진 삶 | `essay-04-grain-boundary-cover.jpg`, `essay-04-grain-boundary-figure.jpg` | `10.1016/j.mtphys.2022.100960`, `10.3390/nano16171072` |
| Essay 05 | What Happens While a Material Cools / 식어가는 순간에 결정되는 운명 | `essay-05-cooling-memory-cover.jpg`, `essay-05-cooling-memory-figure.jpg` | `10.1016/j.apsusc.2026.166846` |
| Essay 07 | Why We Build Crystals in Vacuum / 왜 굳이 진공에서 결정을 쌓는가 | `essay-07-vacuum-sve-cover.jpg`, `essay-07-vacuum-sve-figure.jpg` | `10.3390/nano16171072`, `10.1016/j.apsusc.2026.166846` |
| Essay 08 | From Hard Silicon to Soft Polar Solids / 단단한 실리콘에서 부드러운 극성 고체로 | `essay-08-silicon-to-soft-cover.jpg`, `essay-08-silicon-to-soft-figure.jpg` | `arXiv:2608.28104` (`Y. M. Lee et al.`), `arXiv:2610.17809` (`I. Maeng et al.`) |
| Essay 09 | Turning a Solar Absorber into a Terahertz Eye / 태양빛을 잡던 결정이 테라헤르츠의 눈이 될 때 | `essay-09-thz-eye-cover.jpg`, `essay-09-thz-eye-figure.jpg` | `10.1002/smsc.202300186`, `10.1016/j.mtphys.2022.100960` |
| Essay 10 | Twenty-Seven Years at the Surface / 표면에서 보낸 27년 | `essay-10-surface-27yr-cover.jpg`, `essay-10-surface-27yr-figure.jpg` | 27-year archive (1999–2026), `10.1016/j.apsusc.2026.166846`, `10.3390/nano16171072` |
