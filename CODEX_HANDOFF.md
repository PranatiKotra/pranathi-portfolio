# kpranathi.in — Codex project handoff

Prepared 12 December 2026. This document contains public-safe project context.
Private career sources and knowledge graphs remain outside the GitHub handoff.

## Start here in a new session

1. Connect GitHub and select **PranatiKotra/pranathi-portfolio**:
   <https://github.com/PranatiKotra/pranathi-portfolio>.
2. Read `AGENTS.md`, this document and `README.md`.
3. Inspect `git status`, branch, remote, recent history and remote changes. Do not
   overwrite uncommitted work. Check repository permissions before pushing.
4. Check the owner's latest task. Preserve the current approved design and content;
   do not interpret a handoff as a request to redesign or republish the site.
5. If private context is needed, request access to the owner's separate private
   handoff. A GitHub connection alone does not provide local private files.

GitHub authentication belongs to the new session. The prior successful connection
does not transfer credentials. Keep tokens, login codes and credential-manager
output out of files and tool output. The account spelling `PranatiKotra` is the
actual GitHub owner; the website identity remains Pranathi Kotra. The owner also
asked for the GitHub account display name to be **Pranathi** only. That profile
setting was not confirmed changed; do not change the website name to satisfy it
or report the profile update complete without checking it.

## Approved baseline and hosting

- Live website: <https://kpranathi.in/>.
- Last verified website release: `71d9b8c85f3d0f49feeb623d9252fcbe38f6dec2`.
- Most recent website PR: <https://github.com/PranatiKotra/pranathi-portfolio/pull/5>.
- Working branch: `redesign/data-engineering`. Production branch: `main`.
- Existing GitHub Pages source: `main`, repository root `/`; HTTPS enforced.
- `CNAME` must contain `kpranathi.in` exactly. Preserve domain/DNS configuration.
- These are observed historical settings; inspect the actual current remote before
  a future deployment. Do not replace Pages with another hosting service/workflow.

The owner approved the redesign and explicitly authorized its production release.
The release and subsequent consistency/menu fixes were merged and verified live.
This handoff is documentation, not a new design proposal. Do not infer approval for
new content, resume replacements, infrastructure changes or unrelated releases.

## Design: keep it as approved

Recruiter-facing data engineering portfolio: warm ivory, restrained plum/lavender,
self-hosted Manrope, editorial type hierarchy, generous spacing and technical SVG
illustrations. Preserve composition, portrait, section sequence and visual balance.

- Light and dark appearances are approved. Keep system preference, manual choice,
  first-paint application and persistence across routes/reloads.
- Keep the original portrait and its existing white-background behavior in dark
  mode. A portrait alteration was tried and explicitly rejected by the owner.
- Bronze, Silver and Gold are selectable in the illustration and text controls.
  Source-file and SQL nodes also select explanations. Preserve keyboard, touch,
  selected, hover, focus and reduced-motion behavior.
- Keep “Sample data” and “Select a layer to explore.” Sample rows are conceptual
  examples, not measured project outputs. Historical notebook results are separate.
- Architecture nodes are clickable and synchronize with case-study explanations
  and implementation tabs. Preserve their technical meaning.
- Use the existing local official Lucide SVG family, inherited color and consistent
  stroke/size. Use suitable internal/external/download/mail/print symbols. Do not
  reintroduce emoji arrows, icon fonts or decorative Unicode UI arrows.
- The final mobile menu is part of the header in normal document flow. It expands
  below the unchanged top controls, with aligned two-column links, a restrained
  divider and an unboxed Resume link. It pushes the hero below it, never over it.
  Keep Menu/Close labels, Escape/focus return, outside-tap close, link-selection
  close, breakpoint reset and theme switching while open.
- Supporting text, labels and captions were made more readable; preserve those
  gains, 44px mobile targets, 16px mobile form fields and visible focus states.
- Native contact selection stays theme-aware. Inline errors identify required or
  invalid input and focus the first invalid field. The form opens an email draft;
  it does not send/store messages. No-JavaScript visitors get a direct-email link.
- Resume printing uses a readable light palette even after dark-mode browsing.

Apply `design-taste-frontend`, `redesign-existing-projects` and
`web-design-guidelines` skills when available, within these owner constraints.
Do not use a generic skill preference to override the approved identity or scope.

## Professional content and resume rationale

The positioning is a credible transition toward data engineering, grounded in
actual study, implementation and analytics experience. The refined resume was made
to improve readability, selectable text, recruiter/ATS clarity, evidence-backed
technical wording and working professional hyperlinks. It is not permission to
inflate training or planned work into production experience.

- Keep Accenture, Qualcomm and DP-750 prominent professional credibility signals.
- Separate current employment, pre-boarding Databricks training, internship
  analytics/reporting and personal learning implementations.
- Keep Accenture PLM/enterprise tooling within the verified training scope unless
  new owner-approved evidence establishes more. NETVIBES Data Factory Studio is
  not evidence of Azure Data Factory experience.
- Fire Incident is source-backed implemented learning work, with separate batch,
  streaming and declarative SQL examples. Do not call it a production deployment.
- RetailIQ and TransitPulse remain planned. Avoid repeated descriptions and do not
  give them equal homepage prominence to implemented work.
- Keep academic archives distinct. Do not turn old exercises into new delivery.
- Use genuine certification artwork. An official certification-overview URL is not
  a personal credential verification URL. Do not invent dates or verification links.
- Remove internal audit/verification jargon from public copy; write naturally.

**Canonical public PDF:**
`public/Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf`

Verified SHA-256:
`60aac03249e4b6e71a664bfa41a03c75c7cbd1041800102eed5cf76491b6ea75`

It matched the approved private refined PDF byte for byte at handoff. Its checked
links cover email, website, LinkedIn, GitHub and the Fire Incident source repository.
`resume.html` is the web-readable presentation. Preserve both unless the owner
approves new content. `public/KPranathi_Resume.pdf` is an original historical asset;
keep it recoverable, not as the primary download. Private future/planning drafts
are not approved public resumes.

## Fire Incident: evidence and improvement boundary

### Screenshot evidence recovered in the current session

The case study now includes three faithful screenshot crops under
`public/fire-evidence/`, rendered from `content/projects.json` by the shared build.
The saved graph shows `Sffd_Pipeline` **Completed** on 22 January 2026 at 5:23 PM,
with both Fire Calls and Fire Incidents Bronze–Silver–Gold branches. The other
captures show batch Delta creation and revised Bronze column mapping. The
workspace identity panel is cropped out; SQL, results and graph pixels are
unchanged. The manifest records original filenames, hashes and crop rectangles.

This updates the older syntax-only assessment below: a historical training run
is now evidenced. Do not claim a new run, validated Gold values, production
operation, restart recovery or measured throughput. Reconciliation and a
documented reproducible environment remain next steps. The revised local
`Complex_CaseStudy_DeltaLiveTables (1).html` matches the repository's corrected
header aliases and column-mapping SQL. Assignment example images were excluded.

Source repository:
<https://github.com/PranatiKotra/databricks-fire-incidents-pipeline>.

The portfolio describes batch SQL, CSV ingestion with Auto Loader/Structured
Streaming, Delta writes, and Bronze–Silver–Gold SQL definitions. Historical notebook
outputs support selected analytical results. They do not establish processing
benchmarks, robust restart recovery, business deduplication or production operation.
Do not combine the three implementations into an invented end-to-end deployment.

Keep limitations visible until resolved by actual implementation and evidence.
The separate proposed repository backlog covers:

1. CSV header/schema alignment, malformed-input fixtures and field mapping.
2. Reproducible inputs, environment, parameters and execution instructions.
3. Streaming stop/restart and checkpoint-recovery validation.
4. Explicit business keys, duplicate/replay/correction policy and tests.
5. Automated data-quality and reconciliation tests with intentional failures.
6. Reproducible DLT execution and Gold aggregate reconciliation; historical
   completion is now evidenced by the recovered screenshot above.
7. Measured throughput/latency/cost with reproducible workload and runtime details.
8. Actual demo/deployment configuration, run evidence, monitoring and teardown.

This backlog is proposed work, not work completed during the portfolio refinement.
Never remove limitations or invent results to make the portfolio stronger.

## Architecture and editing map

Static HTML/CSS/JavaScript; Python standard-library generator; no runtime framework,
server endpoints, trackers, remote fonts or application package dependencies.

| Path | Purpose |
| --- | --- |
| `content/profile.json` | Public experience, contact and skill/evidence categories |
| `content/projects.json` | Project status, sources and case-study content |
| `scripts/build.py` | Shared shell, page templates, social links and diagrams |
| `scripts/local_icons.py`, `public/icons/` | Local official Lucide SVG definitions/license |
| `style.css`, `refinements.css`, `interactions.css` | Existing style layers; final interaction/mobile rules in the last file |
| `theme-init.js` | Appearance before first render |
| `script.js` | Progressive enhancement and interactive state |
| `public/` | Approved images, fonts, badges, illustrations and public PDFs |

Nine routes: `/`, `/resume.html`, `/notes.html`, `/projects/index.html`,
`/projects/fire-incidents.html`, `/projects/retailiq.html`,
`/projects/transitpulse.html`, `/projects/archive.html`, `/404.html`.
Keep existing section anchors and root-hosted routing, including nested 404 assets.
Generated HTML is committed because Pages serves the repository root.

Do not rerun `scripts/prepare_assets.py` casually: it is one-time preparation that
copies the private approved resume and regenerates original-derived assets.
`scripts/research.py` is historical research tooling, not a normal build step.

## Build and validation

```powershell
python scripts/build.py
python scripts/build.py --out build
python scripts/validate.py --root build
node --check script.js
python -m http.server 4173 --bind 127.0.0.1
```

Run the server in a separate terminal; do not start a second instance on a used port.
The normal build needs Python standard library only. Review-only browser tools live
in ignored `.review/qa-tools`, and WebKit binaries may need reinstalling in a fresh
checkout. Read the scripts before provisioning them; never commit `node_modules`.

```powershell
npm.cmd install --prefix .review/qa-tools --no-package-lock --no-audit --no-fund playwright-core @axe-core/playwright lighthouse
# Supply Chrome plus Playwright-compatible WebKit for the two-engine scripts.
node scripts/responsive_qa.mjs
node scripts/audit.mjs
node scripts/final_interaction_qa.mjs
node scripts/site_polish_qa.mjs
node scripts/ui_consistency_qa.mjs
```

Inspect actual desktop/tablet/mobile screenshots in both themes after UI changes.
Cover 320/390/768/1440 widths, menu geometry, touch/keyboard/focus, diagrams, no-JS,
reduced motion, contact errors, resume/print, routing and console errors as relevant.
Browser scripts require running local preview and QA dependencies; a fresh clone
does not contain private `.review` results or downloaded browser engines.

Historical verified results, not claims of a new run:

- 9-page build, 230 local references.
- 72 responsive checks; 36 automated accessibility scans with no violations.
- Final menu release: 144 Chrome/WebKit route/size/theme checks, 76 menu checks,
  128 architecture selections; no detected browser errors.
- Live menu release: 36 route checks, 28 menu checks and 96 architecture selections
  across both engines, no detected browser errors; public stylesheet matched Git.
- Prior consistency pass: 16 form/theme/print contexts; 54 screenshot views without
  root overflow or targets under 24px. Mobile primary controls meet 44px.

Automated scans do not establish physical-device or screen-reader user testing.
Rerun relevant checks for new changes; never label historical results as current.

## Publication, privacy and rollback

Preserve existing SEO metadata. The owner deferred Search Console, indexing and
ranking work; do not add these to a maintenance task.

Before an authorized release: reconcile the remote safely, build/check, review the
exact diff and staged inventory, exclude private files, commit and push the scoped
branch, merge through the appropriate GitHub flow, wait for Pages, then verify the
public HTTPS site. Verify the deployed commit, actual live assets, all routes,
responsive menu, interactive diagrams, themes, resume, links, fonts and console.
Do not claim success from localhost or a successful push alone.

Keep a rollback commit and restore through a new commit/PR; do not reset shared
history. The menu fix can be rolled back by restoring its two changed files from
`b65e7335d8b0a888f06e386297bf777121bae1a2`. Earlier rollback tags include
`portfolio-before-redesign-20261210`, `portfolio-before-icon-menu-20261212` and
`portfolio-before-whole-site-polish-20261212`.

Private materials include original/updated knowledge graphs, evidence matrices,
employment records, private research, career roadmaps, salary information, future
resume drafts and review tooling credentials. They must not be pushed, served,
indexed, embedded into JavaScript or included in public assistant/retrieval data.
Keep `.review/`, offline review folders/ZIPs, dependencies and private sources
ignored. Check the staged files and production payload, not just `.gitignore`.

Prior portable review packages contain embedded screenshots, offline HTML, PDF,
Markdown findings, interaction captures, QA results and the approved resume. They
are private local review artifacts, not part of a GitHub clone or production site.
Older packages predate the latest menu fix: refresh screenshots and manifests when
a new complete review is requested. Verify actual archive contents and file hashes;
do not rely on a report's list or localhost hyperlinks. Deliver actual files.
