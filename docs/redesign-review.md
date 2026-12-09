> Historical first-redesign report. The final refinement review and current QA are in [premium-refinement-review.md](premium-refinement-review.md). Portable artifacts are in the two review packages.

# Redesign review · 9 December 2026

## Review status

The complete redesign is available locally at **http://127.0.0.1:4173/** on branch **`redesign/data-engineering`**. No push, merge into production, DNS change or live deployment has been performed. Owner visual approval is required by the supplied brief before publication.

Local gallery: **http://127.0.0.1:4173/.review/review.html**. Screenshots, raw audit JSON and Lighthouse HTML reports are retained in ignored `.review/`. These artifacts are deliberately excluded from the deployment build and Git.

## Original audit

The repository used plain HTML, CSS and JavaScript, without package dependencies, a bundler, router or repository-defined Actions workflow. The live domain returned HTTP 200 from GitHub Pages. The local checkout initially lacked `CNAME`; the remote `main` contains exactly `kpranathi.in`, which has been restored unchanged in the redesign. The refreshed remote tip was `6d965a8`; its changes relative to the initial local commit are CNAME history only.

The live portfolio had one page, one personal photograph and one scanned resume PDF. There were no genuine certificate images, project thumbnails, analytics screenshots or other pages in the live repository tree. All repository files and original assets were inspected; the original PDF and photograph were visually reviewed. Original desktop and mobile live captures are preserved, along with complete captures of the identical local backup after scrolling through the reveal animations.

Original tokens were cool grey, muted teal and dusty rose; typography used an Inter/system stack, with large rounded panels, broad shadows, glass effects, floating decorative tool labels and repeated card layouts. Navigation targeted sections on one page. The hero still described a student/enthusiast, the employment record omitted the current Accenture role, projects lacked source links and detail, and credentials omitted DP-750 and Claude. The description metadata still described a B.Tech student. Canonicals, social metadata, structured data, a sitemap and a custom 404 were absent.

The original mobile reveal behavior could leave unvisited content invisible in captures. The mobile menu referred to a nonexistent `mobileNav` rather than the navigation it controlled. The original contact form constructed an email draft, so that behavior is retained with clear copy and native validation. Original unsupported resolution/engagement percentages and disputed record/dashboard counts are excluded in favor of the refined resume.

The reference [vaditya.in](https://vaditya.in/) was read and visually inspected for the separation of professional work, independent projects and technical detail. Its layout, illustration and personal content have not been copied. The new site has its own ivory/plum/lavender palette, Manrope typography, lakehouse illustration and project-first hierarchy.

## Design and architecture

- Native static stack retained; no framework migration or runtime dependency.
- Warm ivory `#F8F7F4`, plum `#211D35`, restrained lavender `#6F559F` and soft violet surfaces.
- Design variance 6, motion 3, density 4: asymmetric editorial hero, static technical diagrams, short control transitions and no looping decorative motion.
- One 4px corner scale; shared spacing, typography and appearance tokens.
- Reusable Python case-study renderer backed by structured JSON.
- Dedicated pages only for substantial case studies, notes, archive and readable resume.
- Static content remains accessible without JavaScript; navigation expands naturally and all implementation panels remain visible.
- Keyboard skip link, clear focus, semantic landmarks, reduced motion, keyboard tab controls, labelled forms and local image dimensions.
- Light and dark appearance retained with optional local preference storage.
- Technical diagrams support contained horizontal scrolling on narrow displays instead of forcing page overflow.
- SEO titles, descriptions, canonicals, Open Graph/Twitter tags, real PNG sharing graphic, Person JSON-LD, sitemap, robots file, favicon and root-aware 404.

## Content verification

| Content | Source used | Publication treatment |
|---|---|---|
| Preferred name and contact | Refined resume and candidate-confirmed profile | Pranathi Kotra; existing email, GitHub and LinkedIn retained |
| Accenture employment | Candidate-confirmed employment details and refined resume | Packaged App Development Associate, May 2026–Present, joined 22 May 2026, Pune |
| PLM exposure | Updated evidence graph and verification report | Explicit professional preparation/training; no fabricated client delivery |
| Pre-boarding | Refined resume | Nov 2025–Mar 2026, explicitly separate from current employment |
| Qualcomm | Refined resume and claim-verification report | Operational Excel/Power BI/JIRA work; approved 1,000+ ticket scope retained; disputed counts and resolution percentage omitted |
| Ozibook | Refined resume | Candidate-reported 1,000+ content records, 10–15 interns, 12 recurring projects; unsupported engagement percentage omitted |
| DP-750 | Candidate-confirmed completion and refined resume | Full credential title; no invented date, ID or personal badge URL |
| Claude certification | Refined resume and public-listing evidence in local profile | Claude Certified Architect – Foundations, September 2026; personal verification URL pending |
| Skills | Source code, refined resume and training evidence | Implementation, internship use, training and foundations distinguished |
| Fire incident pipeline | Current public repository, all three source files, saved notebook evidence | Learning project; source-backed architecture, code excerpts and explicit execution limits |
| RetailIQ | Current public tree and README | Only README and .gitignore exist; all architecture/stack work marked proposed |
| TransitPulse | Requested future direction | Concept only, no fabricated code, repository, results or deployment |
| Academic ML projects | Saved source fragments and public OasisInfobyte repository | Secondary archive; missing data and unverified metrics stated |
| MFA project | Original resume | Academic description only; no security efficacy or public implementation claimed |
| Education | Refined resume | GITAM, B.Tech CSE, 2021–2025, CGPA 8.12/10 |

Primary local source: `Desktop/me/pranathi_resume/refined/Pranathi_Kotra_Resume.pdf`, cross-checked with `Pranathi_Kotra_Resume_Refined.txt`, refinement notes and the claim-verification report. The exact requested PDF basename was not present. The verified refined PDF is copied byte-for-byte to `public/Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf`; this is a filename alias, not a regenerated resume. The future-planning draft has not been published.

Public engineering sources:

- [Fire incident repository](https://github.com/PranatiKotra/databricks-fire-incidents-pipeline), including `src/streaming_pipeline.py`, `src/delta_tables.sql`, `src/dlt_pipeline.sql` and historical notebook exports.
- [RetailIQ repository](https://github.com/PranatiKotra/RetailIQ-Azure-Databricks-Retail-Analytics-Platform).
- [Earlier learning exercises](https://github.com/PranatiKotra/OasisInfobyte).

Fire case-study distinctions: the batch, streaming and DLT files are three examples, not one verified production flow. The Python CSV readers do not explicitly set the header option; schema/header behavior needs validation. Checkpoint configuration is observed but recovery is not independently tested. DLT definitions do not establish a deployed run or quality expectations. No throughput, latency, cost, CDC, MERGE, tuning or production reliability claims are made. The notebook screenshot is a genuine historical result, not a newly generated result or a benchmark.

## Image-by-image asset audit

| Asset | Decision | Details |
|---|---|---|
| `public/self_img.png` | Preserve; reposition; optimize derivatives | Original 1023×1334 portrait, 1,721,090 bytes, untouched. Moved to About; 360px and 720px WebP variants are 13,160 and 37,346 bytes, with responsive selection, dimensions and lazy loading |
| `public/KPranathi_Resume.pdf` | Preserve as backup | Original scanned one-page PDF, 853,360 bytes; file untouched and kept at its existing URL; primary CTA now uses refined PDF |
| Refined resume PDF | Retain as primary download | Verified one-page refined PDF, 162,722 bytes; no future-planning content |
| `public/lakehouse.svg` | New illustration | Original conceptual ingestion/layer illustration; explicitly conceptual, not a screenshot |
| `public/fire-architecture.svg` | New technical illustration | Based on actual source files; separates batch, streaming and DLT paths; unverified deployment indicated |
| `public/retail-architecture.svg` | New proposal illustration | Intended README stack only; marked not implemented in both SVG and page copy |
| `public/fire-notebook-output.webp` | Retain genuine output; optimize | Historical Databricks export cell 31, captured from a file whose Git blob hash matches the current public notebook; 855×732, 33,988 bytes. Caption explains provenance and limits |
| `public/favicon.svg` | New brand asset | Small typographic pk mark |
| `public/social-card.svg` / `.png` | New share assets | Editable vector source and browser-rendered 1200×630 PNG; no synthetic dashboard imagery |
| Manrope WOFF files | New local typography | Five Latin subsets with `font-display: swap`; SIL Open Font License included; no remote font calls |
| Certificates/company photos/project thumbnails | No original assets found | No substitute certificate, invented badge image or fabricated dashboard supplied |

Original portrait SHA-256: `bcf9220d50e03295f125e356fb4ef9b6734098fff1de2089808639d7c8e18433`.

Original resume SHA-256: `7daeb5a0e9622c0600db63907fc9133cc03fbfc71853a5fb259c6e4011b25362`.

Both match the preserved original backup. The initial Git commit `763783f` also remains recoverable. No uncommitted work existed at the start.

## Build and validation

`python scripts/build.py --out build` generates eight static pages. `python scripts/validate.py --root build` checked 184 local references, page headings, canonical tags, unique IDs, fragments, images, dimensions, CSS font references and the unchanged CNAME with zero failures. `node --check script.js` and `git diff --check` passed.

Browser checks cover all eight routes at 320, 390, 768 and 1440 pixels: 32 successful route/layout checks, no page overflow, broken images, hidden main sections or JavaScript errors. Contained diagram/code scrolling is intentional. Interaction checks cover mobile menu and Escape focus return, lakehouse layer selection, appearance persistence, email field validation, actual refined-PDF download, mouse and keyboard case-study tabs, skip link, reduced motion, and no-JavaScript navigation/content.

Automated axe checks cover WCAG 2 A/AA, 2.1 A/AA and 2.2 AA on all eight pages in light and dark appearance: **16 page/appearance runs, zero detected violations**. Manual review is still needed for full accessibility conformance; automated checks do not certify it.

All eight GitHub destinations returned HTTP 200. LeetCode blocks automated checking with HTTP 403. LinkedIn disallows the automated HEAD check with HTTP 405; its existing candidate-supplied URL is retained. No personal credential URL was available to test. No messages were sent and no email-client delivery test was performed.

### Performance measurements

Lighthouse 13.7.0, local Chrome, localhost Python static server. Mobile uses Lighthouse's default simulated mobile throttling; desktop uses the desktop preset. These are individual lab runs, not field Core Web Vitals, production CDN measurements or a statistical benchmark. No field INP can be established before deployment and traffic.

| Measurement | Mobile | Desktop |
|---|---:|---:|
| Performance | 99 | 100 |
| Accessibility | 100 | 100 |
| Best practices | 100 | 100 |
| SEO | 100 | 100 |
| First contentful paint | 1.05 s | 0.29 s |
| Largest contentful paint | 1.13 s | 0.29 s |
| Total blocking time | 118 ms | 14 ms |
| Cumulative layout shift | 0 | 0 |
| Speed index | 1.05 s | 0.29 s |

The mobile run transferred approximately 167 KB. The 1.7 MB original portrait and old PDF are preserved but not loaded by the homepage. Remaining diagnostic opportunities concern the shared stylesheet and development-server cache/compression behavior. Hosting headers are controlled by GitHub Pages; no production caching result is claimed from localhost. Chrome DevTools MCP was unavailable, so measurements use the Lighthouse CLI and Playwright rather than a DevTools MCP trace.

Raw reports: `.review/lighthouse-mobile.report.{html,json}`, `.review/lighthouse-desktop.report.{html,json}`, `.review/accessibility.json`, `.review/static-checks.json`, `.review/browser-checks.json`, `.review/external-links.json`.

## Modified and added file inventory

- Replaced: `index.html`, `style.css`, `script.js`; populated the formerly empty `README.md`.
- Added static pages: `resume.html`, `notes.html`, `404.html`, `projects/fire-incidents.html`, `projects/retailiq.html`, `projects/transitpulse.html`, `projects/archive.html`.
- Added structured content: `content/profile.json`, `content/projects.json`.
- Added build/review tools: `scripts/build.py`, `scripts/validate.py`, `scripts/browser-qa.js`, `scripts/audit.mjs`, `scripts/capture.mjs`, `scripts/research.py`, `scripts/prepare_assets.py`, `scripts/check_external.py`, `scripts/review_artifacts.py`.
- Added site metadata: `.nojekyll`, `robots.txt`, `sitemap.xml`, `.gitignore`; restored the exact remote `CNAME`.
- Added optimized/technical/share assets listed above, local Manrope fonts and license; both original assets remain untouched.
- Added this review report. Local screenshot/research/report artifacts in `.review/` and review tool dependencies are ignored and excluded from `build/`.

## Remaining verification gaps

1. Owner visual approval of the complete redesign before publishing.
2. Personal Microsoft and Claude credential URLs; Microsoft issue date and badge validity. No invented links are shown.
3. Direct certificate images and older Launchpad issuer details are unavailable.
4. Fire-project authorship, full runtime reproduction, restart/quality tests and actual DLT deployment remain unverified. Source review and historical output are not promoted to complete operational validation.
5. RetailIQ implementation and TransitPulse code are not available; future milestones are explicit proposals.
6. LinkedIn/LeetCode require normal-browser/manual destination confirmation; automated response restrictions are documented.
7. GitHub Pages publishing source, HTTPS enforcement and repository branch protection are account settings not independently readable through this unauthenticated repository audit. The public tree contains no custom workflow. Confirm the existing settings before the approval-triggered merge; do not replace hosting or DNS.
8. Production route/404, CDN caching, HTTPS and social-preview behavior can only be checked after approved publication. Real mobile hardware and screen-reader review remain useful follow-ups.

## Deployment instructions, after approval only

The redesigned HTML is already generated at the repository root for the existing GitHub Pages setup. Do not publish `.review/`, review-only npm dependencies or private resume source material.

1. Review the local preview and gallery. Obtain the owner's explicit redesign approval as required in the brief.
2. On `redesign/data-engineering`, fetch `origin` and merge the latest `origin/main` into the redesign branch. The known remote-only change is `CNAME`; keep its exact content `kpranathi.in`.
3. Run `python scripts/build.py`, `python scripts/build.py --out build`, `python scripts/validate.py --root build`, `node --check script.js`, and `git diff --check`. Include all intended static/source files in a redesign commit, excluding ignored review artifacts.
4. Verify **Settings → Pages** retains its existing publishing source and custom domain. If the source is the expected `main` branch `/ (root)`, the committed generated root HTML is ready. If the account uses an external publishing workflow, inspect it and retain its conventions before merging. Do not change DNS, domain ownership or Pages configuration merely to publish this design.
5. Push **the redesign branch**, then open and review a pull request into `main`. Do not push the redesign directly to the production branch.

```powershell
git switch redesign/data-engineering
git fetch origin
git merge origin/main
python scripts/build.py
python scripts/build.py --out build
python scripts/validate.py --root build
node --check script.js
git diff --check
git push -u origin redesign/data-engineering
```

6. After approval and required checks, merge the PR using the repository's permitted strategy. The existing GitHub Pages deployment should publish the generated root files. Monitor the Pages deployment result.
7. Verify `https://kpranathi.in/` and each sitemap URL, a nonexistent nested route (custom 404), CSS/fonts/images, download headers/PDF content, keyboard controls, mobile layouts and the unchanged custom domain/HTTPS. Run fresh Lighthouse reports against the public domain and check share metadata after cache refresh.
8. If a deployment regression occurs, revert the redesign merge through a new reviewed commit/PR and let Pages redeploy. Do not reset shared history. The original commit and untouched assets remain available.
