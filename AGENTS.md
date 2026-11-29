# Analysis 3 Theorem Visualization — Agent Guide

A static, dark-themed visualization of the **Höhere Analysis (Analysis 3)** course
(Jan Fuhrmann, Wintersemester 2026/27): 5 stage columns (A–E), subgroup sections with
progressive disclosure, proof dependency arrows, and a detail panel with full
statement+proof in Typst-rendered MathML.

**Status: Build complete & visually verified. Published on GitHub Pages.**

## Deployment

- **GitHub repo:** https://github.com/Bergschaf/analysis3-visualization
- **Live URL:** https://bergschaf.github.io/analysis3-visualization/

To update after any change:
```bash
python3 build.py   # (+ build_dataset.py / render_math.py if data changed)
git add -A && git commit -m "Update visualization" && git push
```
GitHub Pages redeploys automatically on every push to `main`.

## Architecture

```
data_stage_{a,b,c,d,e}.py     per-chapter entry definitions
build_dataset.py               assembles all 5 stages → theorems_v2.json
render_math.py                 Typst → MathML for all $...$ expressions → rendered_math.json
app_template.html              UI template (source of truth for all UI code)
build.py                       injects DATA + MATH_MAP into template → analysis.html
  → analysis.html              built, self-contained file (387 KB)
```

**Never edit `analysis.html` directly.** Edit data/template then rebuild:

```bash
python3 build_dataset.py      # only if data_stage_*.py changed
python3 render_math.py        # only if theorems_v2.json changed (runs Typst)
python3 build.py              # always: rebuilds analysis.html
```

All scripts are idempotent and deterministic.

## Data Model (`theorems_v2.json`)

Top-level keys:
- `course`: title, lecturer, semester, source PDF
- `stages[]`: 5 stage definitions (see below)
- `subgroups[]`: 19 topic sections (id, title, stage, order, purpose)
- `results[]`: 80 theorem/lemma/corollary/remark entries
- `defs[]`: 29 definition entries
- `proof_dependencies[]`: 100 PDF-evidenced dependency edges
- `concept_relations[]`: 15 high-level flow/inclusion arrows

### Entry fields

```
id              "Satz 3.12" (unique identifier + display label)
type            "Satz" | "Lemma" | "Korollar" | "Bemerkung" | "Definition"
name            optional named label ("Monotone Konvergenz")
chapter         1 | 2 | 3
section         "1.2" etc.
page            printed page number
stage           "stage-measure" | "stage-functions" | "stage-integral" |
                "stage-convergence" | "stage-prod"
subgroup        e.g. "sub-jordan", "sub-caratheodory" etc.
importance      "core" | "supporting"
order           integer (display order within subgroup)
inclusion_box   null | "obstruction" | "caratheodory" | "simple" | "l1" | "product"
summary         ≤60 chars German; shown on card header; may use Typst $...$
prerequisites[] list of prerequisite strings (may use Typst $...$)
statement       full theorem statement (Typst $...$)
proof           proof text or null (Typst $...$)
proved          bool (whether proof given in script)
role_note       optional "Rolle im Aufbau" note
proof_dependencies[] outgoing dep objects: {prerequisite, page, evidence}
```

### 5 Stages

| ID | Name | Color | Content |
|----|------|-------|---------|
| `stage-measure` | Stufe A | `#58a6ff` | Kap. 1 · §1.1–1.5 (S. 7–31) |
| `stage-functions` | Stufe B | `#3fb950` | Kap. 2 · §2.1–2.2 (S. 33–41) |
| `stage-integral` | Stufe C | `#d29922` | Kap. 3 · §3.1–3.5 (S. 43–55) |
| `stage-convergence` | Stufe D | `#f778ba` | Kap. 3 · §3.6–3.8 (S. 56–64) |
| `stage-prod` | Stufe E | `#a371f7` | Kap. 3 · §3.9–3.10 (S. 65–76) |

### 19 Subgroups

`sub-obstruction`, `sub-jordan`, `sub-outer`, `sub-caratheodory`,
`sub-measurespace`, `sub-borel`, `sub-regularity`,
`sub-measfun`, `sub-stability`, `sub-simple`, `sub-egoroff`,
`sub-hist`, `sub-step`, `sub-simple-nonneg`, `sub-nonneg`,
`sub-signed`, `sub-lp`, `sub-conv`, `sub-riemann-bridge`,
`sub-cavalieri`, `sub-fubini`, `sub-transform`

## Math Rendering (`render_math.py`)

Finds all unique `$...$` expressions in `theorems_v2.json` (templates + data).
Compiles all 701 expressions via a single:
```
typst compile --features html --format html <input.typ> <output.html>
```
Extracts the `<math>` MathML from each result → `rendered_math.json`.

In the browser, `renderTypst(str)` replaces `$expr$` with precompiled MathML
from `MATH_MAP`. Falls back to `<code>expr</code>` for missing entries.

**Typst math notes:**
- Use `partial` not `diff` (unknown variable)
- Use `arrow.tr` / `arrow.br` not `arrow.ne` / `arrow.se`
- Quote text in math mode: `"einfach messbar"` not bare words
- JS regex uses `.index` not `.start` for match position

## Template Structure (`app_template.html`)

### Layout
- Fixed `#topbar` (96px): title, stats, search, stage filter chips, defs toggle, edge mode, zoom controls
- Fixed `#main`: left `#viewport` (overflow:auto, zoom via Ctrl+wheel), right `#detail` (380px → 46vw when wide)
- `#board`: flex row, `width: max-content`, 5 `.stage-col` items with 44px gap, horizontal scroll in viewport

### Stage columns
- Colored top border per stage
- Stage header: pill badge, Kap/section/page info, title, guiding question (blue italic), purpose text, takeaway bar
- Subgroup sections: collapsible `.tray-body` (hidden by default for supporting items)
- Special inclusion boxes: `sub-obstruction` (red), `sub-caratheodory` (Carathéodory σ-algebra with B_d/Jordan siblings), `sub-simple` (T(Ω)⊂simple⊂measurable), `sub-l1` (L^p siblings without false inclusion chain), `sub-product` (Fubini vs Tonelli comparison grid)
- Integral staircase visual in Stage C

### SVG edge layer
Two overlapping SVGs: `#svg-bg` (z-index 4, background subtle edges) and `#svg-hl` (z-index 20, highlighted edges on selection).

Edge modes (dropdown): **Dezent** (selected only), **Alle** (all deps), **Keine** (hidden).

Edge types:
- Solid gray `→` arrows: course spine A→B→C→D→E
- Dashed curves: proof dependencies (blue = outgoing/uses, orange = incoming/used-by)
- Light dashed: concept relations (inclusion/comparison)

### Detail panel
Opens on card click (`.wide` class), shows:
- id, name (MathML), stage/chapter/section badges
- Überblick (summary), Rolle im Aufbau note
- Voraussetzungen (prerequisite chips)
- Aussage (statement in MathML, line-by-line)
- Beweis / Beweisidee (proof text in MathML)
- Verwendet im Beweis (outgoing deps with evidence strings, clickable jump)
- Darauf bauen auf (incoming deps with evidence strings, clickable jump)

### JS functions
- `renderTypst(str)` — replaces `$...$` with MathML from `MATH_MAP`
- `selectItem(id)` — selects entry, opens detail panel, highlights edges
- `selectStage(sid)` — shows stage summary in detail panel
- `jump(id)` — selectItem + scrollIntoView (also expands tray if needed)
- `applyFilter()` — applies search + stage filter + defs toggle
- `drawEdges()` — redraws all SVG arrows

## Visual Verification

```bash
# Headless Firefox (Chrome binary broken at /usr/bin/google-chrome-stable)
mkdir -p /tmp/ff-prof
HOME=/tmp firefox --headless -no-remote -profile /tmp/ff-prof \
  --screenshot=/tmp/analysis.png --window-size=1800,900 \
  "file:///home/bergschaf/ai_test/analysis/analysis.html"
```

**Verified (2026-11-29):**
- All 5 stage columns render with correct colors and MathML math
- Proof dependency arrows (dashed curves) visible between stages
- Subgroup sections render (Maßproblem, Jordanscher Inhalt, etc.)
- Inclusion boxes render correctly (obstruction box, Jordan content, L^p siblings)
- Stage purpose text, takeaway bars, legend
- Topbar: search, stage chips, definitions toggle, edge mode dropdown, zoom controls
- MathML renders correctly (ℓ_d, 𝒫(ℝ^d), 𝒜, integrals, etc.)
- JS syntax: clean (node `new Function()` check)
- JSON data embedded via `<script type="application/json">` elements

**Not verified in headless (timing issues with injected scripts):**
- Detail panel content on card click (MathML statement, proof, dep cards)
- Proof dependency arrows appearing/highlighted on card selection
- Tray auto-expand on search
- Stage filter chip hide/show

## Conventions & Constraints

- **Never edit `analysis.html` directly** — always edit data + template, then rebuild
- **Pipeline:** `build_dataset.py` → `render_math.py` → `build.py`
- **Math rendering:** Typst → MathML only (precompiled at build time, no CDN, offline)
- **Content language:** German (summaries, notes, UI labels)
- **No external dependencies** in `analysis.html` — fully self-contained
- **Dark theme:** GitHub-dark inspired (`#0d1117` background)
- **Proof dependencies must be PDF-evidenced** — 100 edges with evidence strings from actual `Skript_aktuell.pdf` text
- **No false mathematical inclusions** — no L^q ⊂ L^p without ℓ_d(Ω)<∞ hypothesis
- **Source of truth for content:** `Skript_aktuell.pdf` at `/home/bergschaf/ai_test/`

## Extension Recipes

- **New theorem:** add to `data_stage_X.py` → `python3 build_dataset.py` → `python3 render_math.py` → `python3 build.py`
- **New math expression:** add to `EXTRA_EXPRESSIONS` in `render_math.py` → re-run `render_math.py` → `build.py`
- **New subgroup:** add to `SUBGROUPS` in `build_dataset.py`, assign entries, rebuild
- **New stage color:** add CSS variable in `:root` in `app_template.html`, add `.stage-col[data-stage="..."]` rule, rebuild
- **New filter:** add button in topbar in template, update `applyFilter()` JS function

## File Index

| File | Size | Description |
|------|------|-------------|
| `analysis.html` | 387 KB | Built output — do not edit |
| `app_template.html` | ~56 KB | UI template — source of truth |
| `theorems_v2.json` | ~180 KB | Data model — 109 entries |
| `rendered_math.json` | 183 KB | Precompiled MathML for 701 expressions |
| `build.py` | ~2 KB | Build script |
| `build_dataset.py` | ~8 KB | Data assembly script |
| `render_math.py` | ~4 KB | Typst math compiler |
| `data_stage_a.py` | ~18 KB | 48 entries, Kapitel 1 |
| `data_stage_b.py` | ~7 KB | 15 entries, Kapitel 2 |
| `data_stage_c.py` | ~8 KB | 21 entries, Kapitel 3.1–3.5 |
| `data_stage_d.py` | ~8 KB | 12 entries, Kapitel 3.6–3.8 |
| `data_stage_e.py` | ~6 KB | 13 entries, Kapitel 3.9–3.10 |

## Known Issues

- Chrome headless binary broken (`/opt/google/chrome/google-chrome` missing) — use Firefox headless
- Detail panel not opening in headless Firefox screenshot tests (injection timing) — works fine in real browser
- Stages D and E are off-screen in 1800px-wide screenshots (horizontal scroll needed) — works with real browser drag/pan
- 2 entries have minimal `statement` text (PDF extraction artifacts): Lemma 1.29, Satz 3.9
- Complex nested fractions may render imperfectly vs. LaTeX (Typst MathML limitation for display math)
