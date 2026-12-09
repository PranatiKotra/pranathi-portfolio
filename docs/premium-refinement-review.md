# Pranathi Portfolio Technical Report

Review date: 10 December 2026. Branch: redesign/data-engineering. Decision: ready for owner visual review; not authorized for publication. No merge, push or deployment has been performed in this refinement pass.

## Executive assessment

The portfolio now gives Pranathi a personal identity alongside a clear Data Engineering direction. Its credibility comes from current Accenture employment, prior Qualcomm analytics and DP-750, followed by a source-backed Databricks learning project. It avoids equating training with client production delivery. Planned lab ideas have materially less homepage prominence than implemented learning-project work.

## Complete original website audit

The original site was a single static HTML page with CSS and JavaScript, one personal photograph and one scanned resume. No framework, build process, separate project pages, certificate images or project screenshots were present. GitHub Pages serves the custom domain; the existing CNAME is preserved. Original source assets remain recoverable and unmodified.

The original hero described a student/enthusiast and gave no immediate professional specialization. The employment timeline omitted the current Accenture role. Repeated glass-like rounded panels, broad shadows and floating tool labels weakened hierarchy. Projects had no substantive implementation detail or source links. The credential section omitted the key current certifications. Mobile reveal logic could leave unvisited sections invisible; menu semantics pointed to a missing navigation target. Canonicals, share metadata, structured data, sitemap and a useful 404 were missing. Some older numerical claims were insufficiently supported and are excluded from the refined public content.

## Original versus redesigned

| Area | Original | Final refinement |
|---|---|---|
| Identity | Small generic brand; student positioning | Named portrait introduction, current professional context and precise qualification |
| Hero | General curiosity statement; floating tool grid | Data Engineering/Cloud/Analytics, personal portrait, custom explanatory lakehouse |
| Credibility | Employers buried in timeline | Accenture, Qualcomm and DP-750 visible directly below hero |
| Work | Two shallow cards | Source-backed case study; separate analytics experience, planned lab and academic archive |
| Planned projects | First redesign gave them prominent rows | Compact closed lab disclosure, with clearly classified work-index page |
| Credentials | Older training only | Primary Microsoft credential with official issuer artwork; Claude secondary; no invented personal links |
| Resume | Scanned original only | Approved refined PDF, intact hyperlinks and readable web resume |
| Mobile/accessibility | Reveal/menu weaknesses | Static readable content, keyboard navigation, focusable code scrolling, reduced motion and dark support |
| Reviewability | Server-based handoff | Embedded-image PDF, standalone offline HTML, readable Markdown and original PNGs |

## Technical architecture and preservation

Plain HTML/CSS/JavaScript retained. Python's standard-library renderer generates nine pages from structured profile/project JSON and shared templates. There are no runtime dependencies, trackers, remote fonts, backend APIs or production environment files. JavaScript enhances menu, theme, layer selection, tabs, email-draft composition and printing; content is statically present. Shared design tokens and a dedicated final refinement stylesheet preserve maintainable responsive behavior.

Original anchors remain. Dedicated pages cover Fire Incident, planned RetailIQ, concept TransitPulse, the academic archive, work index, engineering notes, web resume and 404 alongside the homepage. SEO includes unique titles/descriptions, canonicals, Open Graph/Twitter metadata, PNG sharing graphic, Person structured data, sitemap, robots and a favicon. CNAME remains kpranathi.in; no DNS or GitHub Pages setting has been changed. Review folders and archives are ignored and are excluded from the production build.

## Source-backed professional changes

Employment, education and approved metrics follow the refined resume. The current Accenture role is distinct from pre-boarding. PLM and enterprise analytics are training/preparation. Professional Qualcomm/Ozibook reporting is separate from independent learning-project code. No production client responsibilities, model accuracy, performance results, salary information or internal staffing details are invented. Detailed claim-level limits and resume hyperlink destinations are included in Content_Verification_Report.md.

## Fire Incident evidence and separate backlog

The case study documents actual source files, exact code excerpts, three separate implementation paths, historical notebook output and the difference between configuration, syntax validation and deployed execution. It retains the missing Python CSV-header option, environment-specific DBFS paths, absent reproducibility/recovery/deduplication tests, absent DLT quality expectations and unverified deployed run. It reports no throughput, cost, latency or production benchmark. The separate backlog defines eight work items with acceptance evidence: header/schema validation, reproducibility, checkpoint recovery, duplicate semantics, quality tests, DLT execution, measured performance and deployment evidence. This pass changes the website and prepares a plan; it does not change or execute the Fire Incident repository.

## Design decisions and image evaluation

The final hero is tighter and more personal, with a restrained genuine portrait treatment and readable name. The full portrait remains in About. Manrope and a restrained ivory/plum/lavender palette support technical content without dashboard-template decoration. The custom SVG has corrected input/output relationships. Genuine historical output and official unmodified Microsoft badge artwork are used with provenance. No fabricated dashboards, certificates or photographs are introduced. Image_Asset_Inventory.md includes file-by-file treatment, sizes and hashes; Design_System.md records typography, palette, layouts and interaction rationale.

## QA, accessibility and performance



- 72 route/viewport/appearance checks: nine pages at 320, 390, 768 and 1440 CSS pixels in light and dark appearance. Failures: 0; JavaScript console errors: 0.
- 36 axe runs: nine pages at 390 and 1440 pixels, light and dark, WCAG 2 A/AA, 2.1 A/AA and 2.2 AA tags. Detected violations: 0. Manual-review/incomplete nodes: 28; automated checks do not certify complete accessibility.
- Static production build: 9 pages, 218 references, 0 failures. IDs, fragments, dimensions, alt text, metadata and unchanged custom domain checked.
- Keyboard menu/Escape focus return, medallion-layer controls, dark persistence, email field validation, actual refined-PDF download, mouse/keyboard implementation tabs, skip link, reduced motion and no-JavaScript content/navigation passed.
- Expanded mobile accessibility testing identified unfocusable scrolling code blocks; all code excerpts now accept keyboard focus. Subsequent audit found no detected violations.
- Original photo and old resume remain unchanged. Approved refined resume is byte-identical, one page, with all five expected PDF hyperlinks intact. No email was sent and no Databricks job or DLT pipeline was run.

### Lighthouse lab results

| Metric | Mobile | Desktop |
|---|---:|---:|
| Performance | 99 | 100 |
| Accessibility | 100 | 100 |
| Best-Practices | 100 | 100 |
| Seo | 100 | 100 |
| First contentful paint | 1.206 s | 0.285 s |
| Largest contentful paint | 1.281 s | 0.305 s |
| Total blocking time | 122.500 ms | 9.000 ms |
| Cumulative layout shift | 0.006 | 0.001 |
| Speed index | 1.289 s | 0.376 s |

Lighthouse 13.7.0 in Chrome on a local static server. Mobile uses the default simulated mobile throttling; desktop uses the desktop preset. Single-run local lab values, not field Core Web Vitals or production CDN behavior. Field INP is unavailable. Raw report URLs describe the measured local environment and are diagnostic records, not links needed to review this package.

## Remaining limits

Personal Microsoft/Claude verification URLs remain unavailable. LinkedIn and LeetCode restrict automated destination checks. No field performance, real-device Safari, full screen-reader conformance or postdeployment validation is claimed. The refined site's custom 404 is present; GitHub Pages' actual routing/headers must be verified after an approved deployment. No deployment is authorized by this report.


## Remaining improvements and deployment readiness

Owner visual approval remains outstanding. Personal badge verification URLs and genuine certificate photos are unavailable. Project implementation gaps remain visible rather than being hidden by presentation. Future distinctiveness should come from new genuine outputs, implementation validation and concise engineering notes. Real mobile hardware, Safari and full assistive-technology review remain valuable. Production route/404, caching, HTTPS and live share previews can only be assessed after an approved publication.

This is a locally validated candidate for approval, not an automatically certified accessible site or a proven production data platform. No essential review evidence requires a server. The HTML embeds all PNGs, styling and scripts; the PDF embeds readable screenshot segments; the Markdown contains the findings directly.

## Exact deployment procedure after explicit owner approval only

1. Obtain owner approval for the refined design and content. Keep the current redesign branch; do not publish the review folders or ZIPs.
2. Fetch the latest remote history and inspect changes. The refinement pass performs no merge. At the later authorized deployment stage, reconcile upstream changes on the redesign branch while preserving CNAME and existing publishing conventions.
3. Run the normal static build, clean build, link validation, JavaScript syntax check and the responsive/accessibility scripts. Review any new failures before continuing.

```powershell
python scripts/build.py
python scripts/build.py --out build
python scripts/validate.py --root build
node --check script.js
git diff --check
```

4. Confirm the account's existing GitHub Pages source and custom domain in Settings without changing DNS or inventing a replacement workflow. The public repository has no custom Actions deployment workflow; its current publishing-source setting requires authenticated confirmation.
5. Only after approval, push the redesign branch and open a pull request into the production branch. Review and merge using the repository's permitted process, then monitor the existing Pages deployment.
6. Verify the live domain, every sitemap route, nested 404, images/fonts, download content/hyperlinks, mobile navigation, keyboard controls, HTTPS and social metadata. Re-measure production performance. Revert through reviewed Git history if necessary, rather than resetting shared history.

## Public provenance references

- Fire Incident: https://github.com/PranatiKotra/databricks-fire-incidents-pipeline
- RetailIQ: https://github.com/PranatiKotra/RetailIQ-Azure-Databricks-Retail-Analytics-Platform
- Academic exercises: https://github.com/PranatiKotra/OasisInfobyte
- Official Microsoft credential definition: https://learn.microsoft.com/en-us/credentials/certifications/implementing-data-engineering-solutions-using-azure-databricks/
- Badge artwork: https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-associate-badge.svg

These references establish provenance and can be consulted online; the review evidence, findings, measurements and screenshots are included offline. Issuer pages are not personal credential verification.
