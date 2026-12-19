# AGENTS.md — sigmaflux-dev GitHub presence

Read this before changing anything in `sigmaflux-dev/sigmaflux-dev`,
`sigmaflux-dev/sigma-shot`, their READMEs, release notes, social previews or
static graphics. The full rules are in [GITHUB_DESIGN_SYSTEM.md](GITHUB_DESIGN_SYSTEM.md).
A new product README starts from [templates/PRODUCT_README_TEMPLATE.md](templates/PRODUCT_README_TEMPLATE.md).

## Non-negotiables

- **Facts only.** Every feature, requirement, link and limit is verified in the
  product or live source before publishing. Never invent metrics, users, awards,
  screenshots or UI states. Do not edit a page to look finished when a fact is
  missing — leave it out and tell the owner.
- **Sigma Shot is closed source.** Its source code is not published; never call
  it open source. Never hide: no Apple notarization (first launch via right-click
  → Open or Privacy & Security → Open Anyway), macOS 14+, Apple Silicon only,
  full-page limits (48 screens, 16 000 px height, 150 MB), image search sends
  the image to Yandex/Google only when the user chooses it. Known limits stay
  visible in both languages.
- **Identity.** `Daniil Frolov` · `Founder · Engineering · Technology` ·
  `Building Mosdisplay & Sigma Flux at the intersection of electronics
  engineering, materials science, and intelligent automation.` Profile copy is
  English; product README is Russian primary with an optional English mirror.
- **Links.** Verified live links only (HTTP 200 and the right owner). Each URL
  appears once per page across sections. Company sites live only in Companies,
  channels only in Media & communities, personal page only in Personal. Do not
  add a link to a section to fill space.
- **Visuals.** Editorial Minimalism × Engineering. No emoji headings, badge
  walls, stats/trophy cards, counters, skill bars, animated banners, neon
  gradients, trackers or external badge services. Local assets only. Brand marks
  are original files, untouched. Self-made rounded shapes use G2 paths from
  `tools/g2.py` with the radius scale in the design system.
- **Boundaries.** Never change the avatar, username, security/privacy settings or
  access rights. Never modify Sigma Shot binaries, tags, version numbers or
  published build contents to change presentation; release notes edits touch
  the body only. No personal data beyond what the owner already publishes.

## Repository map

- `README.md` — profile README (masthead + sections 01–05).
- `assets/trace-rule.svg` — signature divider; `assets/brand/*` — original
  Mosdisplay and Sigma Flux marks; `assets/projects/sigma-shot.png` — project icon.
- `tools/g2.py` — G2 path generator (`--selftest`, `W H R [N]`), exponent 4.0.
- Graphics type: Inter (SIL OFL, https://rsms.me/inter/) only; button labels are
  outlined paths, social previews are `1280×640` PNG rendered from Inter.
- `templates/PRODUCT_README_TEMPLATE.md` — product README skeleton.
- `sigma-shot` repo: `README.md` (RU), `README.en.md` (EN), `assets/download-button*.svg`,
  `assets/social-preview.png`, `icon.png`, `screenshots/editor.jpg`, `screenshots/colors.jpg`.

## Workflow

1. Read the design system. For copy changes, check the live product/source first.
2. Make the smallest edit that fully solves the task; reuse existing assets and
   helpers instead of adding a second visual language.
3. Generate SVG geometry with `python3 tools/g2.py W H R`; run `--selftest`.
4. Check every URL and make sure no URL repeats on the page.
5. Publish, then open the real GitHub page and inspect desktop 1440 px and mobile
   375 px in light and dark themes: console errors, broken images, horizontal
   scroll, clipping, contrast, alt text. Fix before calling it done.
6. Native GitHub settings: repository description, topics and homepage work with
   the `repo` scope (`gh repo edit`); social preview upload and pinned
   repositories have no public API and are set in the GitHub web UI. Profile
   settings (name, bio, website, social accounts, public email) need a token
   with the `user` scope; public email must be verified on the account. Only edit
   the profile fields the owner asked for.

## Pull request / commit hygiene

Short factual commit messages. Do not commit screenshots, reports, tokens or
secrets to these repositories. If a new product or channel appears, update
`README.md` and this file only where the shared standard changed.
