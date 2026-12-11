# Pranathi Kotra · Data engineering portfolio

Static HTML, CSS and JavaScript for [kpranathi.in](https://kpranathi.in/), hosted on GitHub Pages. The redesign is prepared on `redesign/data-engineering`; publishing requires the owner's visual approval.

## Preview

```powershell
python -m http.server 4173 --bind 127.0.0.1
```

Open http://127.0.0.1:4173/. The private local review gallery is at http://127.0.0.1:4173/.review/review.html when review artifacts are present.

## Edit and build

- `content/profile.json`: professional experience, contact information and evidence-based skill categories.
- `content/projects.json`: project status, technology lists, source links and case-study sections.
- `scripts/build.py`: shared HTML shell, homepage, resume, notes and case-study renderer.
- `scripts/local_icons.py` and `public/icons/`: locally vendored Lucide SVGs (ISC license), with shared sizing/strokes and action-specific icons. No icon font or runtime package is needed.
- `style.css`: design tokens and responsive layouts.
- `interactions.css`: shared light/dark tokens, SVG states and focus treatments.
- `theme-init.js`: system or saved appearance applied before rendering.
- `script.js`: progressive enhancement for navigation, appearance, layer controls, case-study tabs and email drafts.
- `public/`: genuine photographs, resume PDFs, local fonts and technical illustrations.

The HTML is committed so GitHub Pages does not need Python or Node at runtime. Rebuild after editing structured content or templates:

```powershell
python scripts/build.py
python scripts/build.py --out build
python scripts/validate.py --root build
node --check script.js
```

The standard build uses only Python's standard library. `build/` is a clean, ignored deployment artifact. There are no runtime packages, JavaScript framework, remote font requests, trackers or server endpoints.

## Pages

- `/`: work, experience, competencies, credentials, about, notes and contact.
- `/projects/fire-incidents.html`: source-backed Databricks learning-project case study.
- `/projects/retailiq.html`: clearly marked planning-stage platform.
- `/projects/transitpulse.html`: future streaming-project concept.
- `/projects/archive.html`: earlier academic work.
- `/projects/index.html`: work index separating implementation, professional analytics, planned lab concepts and academic work.
- `/notes.html`: two source-grounded technical notes.
- `/resume.html`: readable resume and refined PDF download.
- `/404.html`: GitHub Pages error page.

Original home-section anchors (`#hero`, `#about`, `#skills`, `#experience`, `#projects`, `#certifications`, `#contact`) remain valid. Keep root hosting and `CNAME` set to `kpranathi.in`.

## Review tooling

Detailed content-verification and historical review records live privately in ignored `.review/internal/`. Portable review documents and archives are also ignored and excluded from the production build. Public project pages use a natural technical walkthrough, with limitations collected under next steps.

The optional browser scripts use review-only tools installed with:

```powershell
npm.cmd install --prefix .review/qa-tools --no-package-lock --no-audit --no-fund @axe-core/playwright lighthouse
node scripts/audit.mjs
node scripts/capture.mjs
playwright-cli.cmd run-code --filename=scripts/browser-qa.js
python scripts/review_artifacts.py
```

`scripts/research.py` refreshes public repository snapshots and font sources. `scripts/prepare_assets.py` is the one-time local asset preparation step; it uses Pillow, fontTools and PyMuPDF and references the locally verified refined resume. Neither is required for normal edits or production builds. Manrope is self-hosted under the included SIL Open Font License.

## Content rules

Keep learning projects, training, professional delivery and planned functionality distinct. Add personal credential links only when supplied and verified. Do not infer completed implementation from a README. Do not publish future-planning resumes or private employment information.

The contact form opens the visitor's mail application. It does not send or store messages. Without JavaScript, a direct email link is available.

## Portable review packages

`portfolio_visual_review/` contains the twelve named PNGs and the concise visual PDF. `Pranathi_Portfolio_Offline_Review/` contains `Pranathi_Portfolio_Final_Review.pdf`, standalone HTML, 142 original PNGs, two browser-captured interaction GIFs, final content, resume, content review documents and lab reports. Both folders, standalone review files and ZIP archives are ignored and excluded from the production build.

Review-only generation uses Pillow, fontTools, ReportLab, pypdf and PyMuPDF in addition to the browser tools above. After the final build, QA and mobile/desktop Lighthouse runs:

```powershell
node scripts/capture_offline.mjs
node scripts/capture_final_interactions.mjs
node scripts/final_interaction_qa.mjs
node scripts/svg_contrast_qa.mjs
python scripts/package_review.py
python scripts/verify_review.py
node scripts/verify_offline.mjs
python scripts/seal_final_review.py
```

The HTML uses embedded data images and inline styles/scripts and has been tested from a file URL with networking disabled. The complete PDF segments long pages at readable scale instead of shrinking the entire page into a thumbnail. These packages are for review and are not deployment artifacts.

Use **Pranathi_Portfolio_Final_Offline_Review.zip** for the complete handoff. The seal step checks every archived file against its source bytes and requires the full PDF, offline HTML, Markdown report, screenshots, both GIFs, browser results, resume and QA summary. `Pranathi_Portfolio_Visual_Review.zip` is only the earlier compact visual subset.
