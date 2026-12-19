# GitHub Design System

Editorial Minimalism × Engineering for the `sigmaflux-dev` presence on GitHub.
Use this file for the profile repository, product repositories, READMEs, release
notes and every static graphic attached to them. The same rules live in
[`AGENTS.md`](AGENTS.md); the starting point for a new product is
[`templates/PRODUCT_README_TEMPLATE.md`](templates/PRODUCT_README_TEMPLATE.md).

## 1. Visual concept

A technical broadsheet: generous white space, native GitHub typography, hairline
rules, numbered sections, original brand marks and one electric-blue accent.
Restraint signals confidence; nothing is decorated unless it carries meaning.

- **Editorial** — masthead, numbered index, captions, clear hierarchy.
- **Engineering** — precise geometry (G2 corners, a circuit-trace rule), exact
  facts, no marketing inflation.
- **Individual** — the trace rule, company plates and product rows are ours; no
  README-generator look.

Signature elements: centered masthead with `<sub>` role line; trace rule
`assets/trace-rule.svg`; ordered H2 headings `01 · Name`; original brand plates;
G2 download button. Never use: emoji headings, Shields.io badge walls, trophy or
stats cards, skill bars, counters, visitor badges, animated banners, neon or
rainbow gradients, third-party trackers, invented logos.

## 2. Voice and language

Profile: English. Product README: Russian primary, English mirror when provided,
each with a plain-text switcher (`Русский` · `English`) at the top. Write short
factual sentences. Say what a feature does, what it needs and what it cannot do.
Do not call a product open source; do not hide limits, signing status or costs.
Keep the identity line verified: `Daniil Frolov · Founder · Engineering ·
Technology`.

## 3. README architecture

**Profile (`sigmaflux-dev/sigmaflux-dev/README.md`)**

1. Masthead: name, role, one-sentence positioning, trace rule.
2. `01 · Companies` — two equal plates: original logo, name, discipline, one
   factual line, one website link. Keep cells the same height on desktop.
3. `02 · Areas of focus` — 3–4 bullets, plain company names (no links).
4. `03 · Selected projects` — row per project: icon, name, one paragraph, links.
   Add new projects by duplicating the row; strongest project first.
5. `04 · Media & communities` — H3 groups `Personal`, `Mosdisplay`, `Sigma Flux`;
   within a group use short category lines (`Read`, `Watch`, `Telegram`,
   `Follow`) separated by `·`. Only links verified live.
6. `05 · Contact` — one work email plus one feedback route.

Every URL appears in exactly one section. Do not repeat a company site in Media,
do not link a company name in the intro, do not repeat a project in Focus.

**Product repository** — follow the template order: header (icon, title,
positioning, primary download, metadata) → benefits → real screenshot(s) →
features → hotkeys → install → first launch / Gatekeeper → privacy → known
limits → feedback → developer note. **Release notes** — one-line outcome, short
grouped bullets, install/requirements, link to the README. Facts first.

## 4. Typography

Type system: **Inter** (SIL OFL) for every graphic we author — SVG buttons,
social previews and raster layouts. One family; weight, size and tracking carry
the hierarchy, with no second decorative face. SVG labels are outlined paths so
rendering never depends on installed fonts; HTML builds load the variable font
(100–900). The system serif is not part of this identity.

Scale at 1× (1280×640 social preview): display 92–98 px / weight 680 / tracking
−0.035 to −0.04 em; brand mark 32–34 px / 650 / −0.02 em; lead 25 px / 450 with
bold names at 650; body and tagline 20–28 px / 430–580; uppercase eyebrow and
meta 15–16 px / 600–650 / +0.12–0.17 em. Button label 19 px / 620 on a 56 px
button. No essential text below 12 px in graphics. Tabular figures only for
numeric columns.

Markdown body, headings and links use GitHub's native type stack: GitHub strips
custom fonts and `style`, and replacing prose with images breaks theme
switching, search, translation and screen readers. Keep text in Markdown; do
not emulate fonts with `<font>`, `style` or paragraph images. H1 is the name or
product; H2 carries the index (`## 04 · Media & communities`); H3 groups items
inside a section. Headings use sentence case except proper names. `<sub>` in
capitals is only for role lines, metadata and captions (`FOUNDER · ENGINEERING
· TECHNOLOGY`). Link text is descriptive (`Latest release`, `@sigmaflux`),
never "click here"; arrows `→` and `↓` may follow a label.

## 5. Color system

README text uses GitHub's native palette. Static images pick from these tokens
and hold their own contrast in both themes. Accent is a glaze: at most ~10% of
a composition.

| Token | Light | Dark |
| --- | --- | --- |
| Surface | `#FFFFFF` | `#0D1117` |
| Subtle surface | `#F6F8FA` | `#161B22` |
| Ink | `#1F2328` | `#E6EDF3` |
| Muted ink | `#57606A` | `#9198A1` |
| Hairline | `#D1D9E0` | `#3D444D` |
| Link / focus | `#0969DA` | `#4493F8` |
| Neutral graphic | `#6E7781` | `#8B949E` |

Brand: Sigma Flux `#4479FB`, Mosdisplay `#007AFF`; both are identity fills with
white marks, not body-text colors. Action fill and accent text on light:
`#2563EB` (white text 5.17:1); accent text on dark: `#6E9BFF` (7.03:1).
Measured: `#2563EB` passes AA normal text with white (5.17:1); `#4479FB` (3.91:1)
and `#007AFF` (4.02:1) on white pass only for large/graphic use. `#6E7781` works
on both light and dark surfaces for non-text graphics (4.55:1 / 4.16:1). On dark,
never place `#2563EB` as text; never place `#57606A` on dark.

## 6. G2 geometry

Self-made rounded shapes use curvature-continuous (G2) corners built from a
superellipse (the geometry of CSS `corner-shape: squircle`), never circular arcs.
Exponent `n = 4.0`. Each corner is two mirrored cubic Bézier halves meeting on
the 45° diagonal: control points at the edge are collinear with the edge (zero
curvature at the join) and the first handle is solved so curvature at the
diagonal equals the superellipse curvature; mirror symmetry matches the second
half. Generate paths with `python3 tools/g2.py W H R N` — never hand-tune.

Radius scale follows the brand sites: `4 8 12 16 20` px. Use `12` for 56 px
buttons and `16–20` for plates; radius never exceeds half the shorter side.
Optical corrections: center icons by visual mass, not bounding box; let
arrowheads overhang their cap line; pad logos by 2 px inside plates. Never
round, recolor or add effects to official logos — G2 is only for our own shapes.
No G2 shape below 20 px tall.

## 7. Spacing and layout

4 px base: `4 8 12 16 24 32 48 64`. In Markdown, rhythm comes from blank lines,
short paragraphs and `<br>` inside mastheads; HTML tables are for parallel data
only (company plates, project rows). Center the masthead and the two company
plates; keep all prose left-aligned. Use `width`/`height` attributes on images
and keep the composition readable at 375 px: nothing may scroll horizontally,
tables must not clip, link lines wrap cleanly. Prefer fewer, stronger blocks to
a long stack of lists.

## 8. Iconography and imagery

Original assets only: Mosdisplay mark (`assets/brand/mosdisplay.png`), Sigma Flux
mark (`assets/brand/sigma-flux.png`), Sigma Shot icon (`icon.png`), untouched in
color and shape. Minimum display 32 px, recommended 56–96 px. Simple Icons (CC0)
monochrome glyphs are allowed in neutral `#6E7781` at 16 px only if a list truly
needs them, never colored. No emoji as icons or headings. Screenshots are real
captures of the shipped product, full frames, no montage, no fabricated UI, no
retouching that hides limits; caption below with `<sub>` saying what is shown.

## 9. Buttons and links

One primary action per product page: the G2 download button
(`assets/download-button.svg` 267×56, `-en.svg` 272×56; fill `#2563EB`, white
outlined Inter label, 18 px glyph) linking to `releases/latest`; alt text names
the action and platform (`Скачать Sigma Shot для macOS`). Never scale above 1×.
Secondary actions are plain text links. Install steps keep their own text link.

## 10. Social preview, logos and releases

Social preview: `1280×640` PNG/JPEG under 1 MB; light paper or ink board, 64 px
safe margins, title, real icon, one-line promise, Inter only, same tokens.
Upload it manually in repository settings; GitHub has no public API for it.
Logos and avatars: only official files or the owner's own graphics; never
restyle a brand mark. Release notes: one-line outcome, grouped facts, install /
Gatekeeper and requirements, under ~300 words, link to the README. Notes edits
never touch the tag, binaries, version or source.

## 11. Light, dark and accessibility

Every page is checked in light and dark before publishing. Native Markdown
adapts by itself; images must be theme-neutral or switch with
`<picture><source media="(prefers-color-scheme: dark)" srcset="…dark.svg">`.
WCAG 2.2 AA: 4.5:1 body text, 3:1 large text and graphics; every informative
image has alt text, decorative images use `alt=""`; never encode meaning by
color alone; keep heading order; links and buttons are real links with visible
native focus.

## 12. Performance limits

Local assets only — no external fonts, CSS, scripts, pixels or badge services.
SVG for rules, icons and buttons (≤ 12 KB each); JPEG for real screenshots
(quality 82–86, ≤ 250 KB); PNG for marks and social previews (≤ 1 MB). A README
carries at most ~6 images and ≤ 1.5 MB total, with intrinsic `width`/`height`.
No GIFs, embeds, animations or duplicates. Reuse repository-local files; never
hotlink raw files from other repos.

## 13. Quality criteria

Publish only when all hold: copy is factual and limits are visible; every URL
returns 200 and appears once per page; no forbidden patterns; light and dark,
1440 px and 375 px screenshots show no overflow, clipping or contrast failure;
alt text and headings are complete; original logos are untouched; G2 paths come
from `tools/g2.py`; release assets, tags and account security are unchanged;
README, docs and templates still match this file.
