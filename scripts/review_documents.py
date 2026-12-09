"""Sanitized, self-contained prose for the offline review package."""
from pathlib import Path
import json,hashlib,shutil
from html.parser import HTMLParser
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Pranathi_Portfolio_Offline_Review'

def write_documents():
    OUT.mkdir(exist_ok=True)
    qa=json.loads((ROOT/'.review/browser-checks.json').read_text())
    axe=json.loads((ROOT/'.review/accessibility.json').read_text())
    static=json.loads((ROOT/'.review/static-checks.json').read_text())
    scores={}
    for device in ['mobile','desktop']:
        data=json.loads((ROOT/f'.review/lighthouse-{device}.report.json').read_text(encoding='utf-8'))
        scores[device]={'version':data['lighthouseVersion'],'scores':{k:round(v['score']*100) for k,v in data['categories'].items()},'metrics':{k:data['audits'][k]['numericValue'] for k in ['first-contentful-paint','largest-contentful-paint','total-blocking-time','cumulative-layout-shift','speed-index']},'bytes':data['audits']['total-byte-weight']['numericValue']}
    resume=ROOT/'public/Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf'
    approved=Path(r'C:\Users\vssva\OneDrive\Desktop\me\pranathi_resume\refined\Pranathi_Kotra_Resume.pdf')
    assert resume.read_bytes()==approved.read_bytes(),'Resume differs from approved refined PDF'
    reader=PdfReader(resume)
    links=[a.get_object().get('/A',{}).get('/URI') for p in reader.pages for a in p.get('/Annots',[]) if a.get_object().get('/A',{}).get('/URI')]
    expected=['mailto:pranatikotra@gmail.com','https://kpranathi.in/','https://www.linkedin.com/in/pranathi-kotra-221a04250','https://github.com/PranatiKotra','https://github.com/PranatiKotra/databricks-fire-incidents-pipeline']
    assert sorted(links)==sorted(expected)
    resume_status={'pages':len(reader.pages),'sha256':hashlib.sha256(resume.read_bytes()).hexdigest(),'identical_to_approved':True,'hyperlinks':links,'content_review':'Current role, training-only PLM scope, learning-project qualifications, credentials and education match the approved refined source.'}
    (OUT/'Resume_Verification.json').write_text(json.dumps(resume_status,indent=2))
    shutil.copyfile(resume,OUT/resume.name)
    metrics='| Metric | Mobile | Desktop |\n|---|---:|---:|\n'
    for category in ['performance','accessibility','best-practices','seo']:
        metrics+=f'| {category.title()} | {scores["mobile"]["scores"][category]} | {scores["desktop"]["scores"][category]} |\n'
    for key,label,unit,divisor in [('first-contentful-paint','First contentful paint','s',1000),('largest-contentful-paint','Largest contentful paint','s',1000),('total-blocking-time','Total blocking time','ms',1),('cumulative-layout-shift','Cumulative layout shift','',1),('speed-index','Speed index','s',1000)]:
        values=[f'{scores[d]["metrics"][key]/divisor:.3f} {unit}'.strip() for d in ['mobile','desktop']]
        metrics+=f'| {label} | {values[0]} | {values[1]} |\n'
    violations=sum(len(x['violations']) for x in axe)
    incomplete=sum(sum(x['nodes'] for x in r['incomplete']) for r in axe)
    qa_text=f'''# QA summary - 10 December 2026

## Final local validation

- {len(qa['routes'])} route/viewport/appearance checks: nine pages at 320, 390, 768 and 1440 CSS pixels in light and dark appearance. Failures: {len(qa['failures'])}; JavaScript console errors: {len(qa['consoleErrors'])}.
- {len(axe)} axe runs: nine pages at 390 and 1440 pixels, light and dark, WCAG 2 A/AA, 2.1 A/AA and 2.2 AA tags. Detected violations: {violations}. Manual-review/incomplete nodes: {incomplete}; automated checks do not certify complete accessibility.
- Static production build: {static['html_pages']} pages, {static['local_references_checked']} references, {len(static['failures'])} failures. IDs, fragments, dimensions, alt text, metadata and unchanged custom domain checked.
- Keyboard menu/Escape focus return, medallion-layer controls, dark persistence, email field validation, actual refined-PDF download, mouse/keyboard implementation tabs, skip link, reduced motion and no-JavaScript content/navigation passed.
- Expanded mobile accessibility testing identified unfocusable scrolling code blocks; all code excerpts now accept keyboard focus. Subsequent audit found no detected violations.
- Original photo and old resume remain unchanged. Approved refined resume is byte-identical, one page, with all five expected PDF hyperlinks intact. No email was sent and no Databricks job or DLT pipeline was run.

## Lighthouse lab results

{metrics}
Lighthouse {scores['mobile']['version']} in Chrome on a local static server. Mobile uses the default simulated mobile throttling; desktop uses the desktop preset. Single-run local lab values, not field Core Web Vitals or production CDN behavior. Field INP is unavailable. Raw report URLs describe the measured local environment and are diagnostic records, not links needed to review this package.

## Remaining limits

Personal Microsoft/Claude verification URLs remain unavailable. LinkedIn and LeetCode restrict automated destination checks. No field performance, real-device Safari, full screen-reader conformance or postdeployment validation is claimed. The refined site's custom 404 is present; GitHub Pages' actual routing/headers must be verified after an approved deployment. No deployment is authorized by this report.
'''
    (OUT/'QA_Summary.md').write_text(qa_text,encoding='utf-8')
    design='''# Design system and visual rationale

## Identity

An editorial portfolio for early-career Data Engineering recruitment. The person appears before the architecture: a restrained 54-62px portrait treatment and a readable name introduce Pranathi. A fuller original portrait remains in About. Both use genuine, unaltered identity imagery; only web derivatives and CSS cropping are used.

## Typography

Self-hosted Manrope, weights 400/500/600/700/800; local Courier New/system monospace for short technical labels. Desktop hero reaches 66px, section headings 32-43px, body copy 12-19px depending on role and viewport. Large headings use negative tracking and balanced wrapping. Small labels are secondary, never the only carrier of important information. No remote font service is needed.

## Palette

| Token | Light value | Role |
|---|---|---|
| Background | #F8F7F4 | Warm ivory canvas |
| Ink | #211D35 | Deep plum text |
| Accent | #6F559F | Lavender actions and selected controls |
| Surface | #F0EDF4 | Quiet section separation |
| Soft | #DCD5EF | Subtle support details |
| Muted | #625C70 | Secondary text |

Dark appearance uses plum surfaces, light ink and a lighter lavender accent consistently across the page. Genuine screenshots and the Microsoft badge retain their source colors.

## Layout and hierarchy

1200px content limit; asymmetric hero; source-backed selected work; an editorial analytics row; timeline experience; evidence-linked competencies; prominent primary credential; portrait-led About; compact notes and contact. Four distinct evidence categories are explicit: implemented learning-project code, professional analytics, planned lab directions and academic archive. Planned lab content is collapsed on the homepage and never presented as completed work. A separate work index makes the full classification reviewable.

Desktop, tablet and mobile use deliberate reflow, not reduced desktop scale. Controls/panels share 4px corners. Hover transitions provide feedback; there is no decorative continuous motion, typing effect, glowing gradient, glass effect, scroll hijack or forced reveal. The homepage remains understandable with JavaScript disabled.

## Illustration

The custom lakehouse SVG is a conceptual teaching illustration. Source lines now enter Bronze and output leaves the analytical Gold layer. It is not a dashboard or a live system. The Fire Incident architecture separately documents the three actual implementation paths; DLT execution is explicitly unverified. The RetailIQ drawing is marked as a proposal.

## Critique and remaining improvements

The result is more personal and credible than the earlier generic tool-oriented hero. Its distinction comes from identity, disciplined evidence hierarchy and specific technical content, rather than excessive visual effects. The technical case pages intentionally borrow documentation's reading clarity. Further distinctiveness should come from genuine new project outputs and validated engineering results, not invented dashboards or portfolio decoration. Personal badge URLs and later real project evidence remain the most valuable additions.
'''
    (OUT/'Design_System.md').write_text(design,encoding='utf-8')
    inventory='''# Image asset inventory

| Asset | Evaluation and treatment |
|---|---|
| self_img.png | Original 1023x1334 portrait preserved byte-for-byte; full portrait in About |
| pranathi-360.webp / pranathi-720.webp | Genuine portrait derivatives; restrained hero identity crop and responsive About image |
| KPranathi_Resume.pdf | Original scanned resume preserved at its existing URL; no longer primary download |
| Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf | Approved refined one-page PDF, copied without modification |
| lakehouse.svg | Original conceptual illustration, refined ingestion/output paths, no fake operational metrics |
| fire-architecture.svg | Actual batch, streaming and DLT source paths; deployment caveat retained |
| fire-notebook-output.webp | Genuine historical export cell 31 showing average-delay SQL; not a new run or benchmark |
| retail-architecture.svg | Clearly labelled proposal, no implemented-state implication |
| microsoft-certified-associate.svg | Unmodified official issuer artwork from Microsoft Learn; generic Associate badge, not personal award verification |
| favicon.svg | Typographic personal pk mark |
| social-card.svg / social-card.png | Editable branded sharing artwork and actual 1200x630 raster rendering |
| Manrope WOFF fonts | Locally served SIL Open Font License typography; no remote requests |

No original certificate photos, company imagery, additional personal photographs or older project thumbnails were available in the portfolio repository. No synthetic certificate, client dashboard or fabricated analytics screenshot has been introduced.

Badge provenance: https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-associate-badge.svg, linked by the official DP-750 certification overview. The official overview verifies credential definition, not the candidate's personal award. The badge is not recolored or used as a personal verification link.

The original photograph and old PDF hashes match the initial repository assets. PNG review screenshots are actual browser captures at original viewport resolution; the two clearly labelled comparison/composite images combine these captures for review only.
'''
    for asset in sorted((ROOT/'public').rglob('*')):
        if asset.is_file():inventory+=f'\n- `{asset.relative_to(ROOT).as_posix()}`: {asset.stat().st_size:,} bytes; SHA-256 `{hashlib.sha256(asset.read_bytes()).hexdigest()}`.'
    (OUT/'Image_Asset_Inventory.md').write_text(inventory,encoding='utf-8')
    verification='''# Professional content verification

## Approved public source

The latest approved refined resume is the primary content authority. The downloadable PDF is unchanged. Its current employer/title, dates, internship history, restrained metrics, technical project qualifications, credentials and education have been checked. No career-planning draft, private employer document, research archive or confidential source material is included in this package.

| Claim | Evidence level and public wording |
|---|---|
| Pranathi Kotra | Candidate-confirmed preferred name; existing email, GitHub and LinkedIn preserved |
| Accenture, Packaged App Development Associate | Candidate-confirmed current employment, May 2026-present, joined 22 May 2026; PLM/enterprise-data exposure explicitly training/preparation |
| Accenture pre-boarding | November 2025-March 2026, separate from current full-time role |
| Qualcomm internship | May-July 2024; Excel, operational/JIRA analysis and Power BI reporting; approved refined-resume 1,000+ ticket scope retained |
| Ozibook internship | August-October 2023; Python/OpenAI API/Power BI content analytics, 1,000+ records, 10-15 interns and 12 recurring projects from the approved refined source |
| DP-750 | Candidate-confirmed completion; full Microsoft title retained; no invented personal URL, credential ID or Microsoft award date |
| Claude Certified Architect - Foundations | Refined resume and existing public-listing evidence; September 2026 retained; no invented personal verification link |
| Fire Incident | Reviewed public source and saved notebook evidence support learning-project configuration and selected historical operations; no new execution, individual authorship proof or production claim |
| RetailIQ | Public README and .gitignore only; proposal, not implemented |
| TransitPulse | Planned concept, no public implementation |
| Academic ML/MFA | Secondary archive, limited to source fragments or approved original resume; no invented accuracy or security claims |
| GITAM B.Tech CSE | 2021-2025; CGPA 8.12/10, consistent with refined resume |

Questionable earlier resolution/engagement percentages and disputed dashboard/record counts remain excluded. Data Factory Studio is a NETVIBES training tool here, not evidence of Azure Data Factory implementation. Unity Catalog, modelling and quality foundations are distinguished from demonstrated project implementation.

## Genuine engineering evidence

Public source: https://github.com/PranatiKotra/databricks-fire-incidents-pipeline. Files reviewed: src/delta_tables.sql, src/streaming_pipeline.py, src/dlt_pipeline.sql, and saved notebook exports. The historical notebook used for the screenshot was checked against its public Git blob hash. Batch, streaming and DLT are separate examples. The Python header configuration, runtime reproduction, restart behavior, duplicates, quality enforcement, DLT execution, measured performance and deployment remain open engineering tasks, detailed in the separate backlog.

The exact screenshot shows saved query output, not elapsed processing performance. The source ledger and technically accurate diagram make the basis for claims visible. A configuration setting is never presented as a tested reliability guarantee.

## Resume content and hyperlink confirmation

The included refined PDF is one page and byte-identical to the approved source. Five /URI annotations exist: email, the public portfolio domain, the candidate's LinkedIn profile, GitHub profile and Fire Incident repository. Destinations are exact below. This establishes document consistency and annotation targets, not a guarantee that third-party sites allow automated access or that email delivery was tested.
'''+''.join(f'\n- {url}' for url in links)+f'\n\nRefined PDF SHA-256: `{resume_status["sha256"]}`.\n'
    (OUT/'Content_Verification_Report.md').write_text(verification,encoding='utf-8')
    shutil.copyfile(ROOT/'docs/fire-incident-technical-backlog.md',OUT/'Fire_Incident_Technical_Improvement_Backlog.md')
    report='''# Pranathi Portfolio Technical Report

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

'''+qa_text.split('## Final local validation',1)[1].replace('## Lighthouse lab results','### Lighthouse lab results')+'''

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
'''
    (OUT/'Pranathi_Portfolio_Technical_Report.md').write_text(report,encoding='utf-8')
    shutil.copyfile(OUT/'Pranathi_Portfolio_Technical_Report.md',ROOT/'Pranathi_Portfolio_Technical_Report.md')
    (OUT/'QA_Results.json').write_text(json.dumps({'browser':qa,'accessibility':axe,'static':static,'lighthouse':scores,'resume':resume_status},indent=2),encoding='utf-8')
    dest=OUT/'lighthouse';dest.mkdir(exist_ok=True)
    for file in (ROOT/'.review').glob('lighthouse-*.report.*'):shutil.copyfile(file,dest/file.name)
    shutil.copyfile(ROOT/'public/fonts/OFL.txt',OUT/'Manrope_Font_License.txt')
    (OUT/'README.md').write_text('''# Portable portfolio review

Start with Pranathi_Portfolio_Complete_Review.pdf or double-click Pranathi_Portfolio_Offline_Review.html. Both embed the visual evidence and need no running server. The HTML contains all 110 original-resolution screenshots; expand any image to review it at full size. screenshots/ contains the original PNG files separately. The PDF splits long pages across readable continuation pages, with overlaps and explicit source-row ranges to avoid omitted content.

The Markdown technical report, design system, asset inventory, claim verification, QA summary, resume and Fire Incident backlog provide the findings directly. Lighthouse raw reports preserve the measured local target in their diagnostic metadata; review does not depend on those addresses. No deployment has occurred. Personal verification URLs remain pending, and planned work is labelled accordingly.

No private employer documents, future resume draft, research archives, API keys, environment files or node dependencies are included. Contact details and photographs are the intentionally public portfolio identity.
''',encoding='utf-8')
    return {'qa':qa,'axe':axe,'static':static,'scores':scores,'resume':resume_status,'report':report,'design':design,'verification':verification,'qa_text':qa_text}

class MarkdownContent(HTMLParser):
    def __init__(self):super().__init__();self.active=False;self.lines=[];self.skip=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='main':self.active=True
        if not self.active:return
        if tag in ['script','style']:self.skip+=1
        if tag in ['h1','h2','h3','h4']:self.lines.append('\n\n'+'#'*int(tag[1])+' ')
        elif tag in ['p','div','section','article','figure','pre','ul','ol']:self.lines.append('\n\n')
        elif tag=='li':self.lines.append('\n- ')
        elif tag=='br':self.lines.append('\n')
        elif tag=='img' and a.get('alt'):self.lines.append('\n[Image: '+a['alt']+']\n')
    def handle_endtag(self,tag):
        if tag=='main':self.active=False
        if tag in ['script','style'] and self.skip:self.skip-=1
    def handle_data(self,data):
        if self.active and not self.skip:self.lines.append(data)

def website_markdown():
    import re
    content='# Final website content\n\nPublic-facing text from the refined static pages. Hidden-by-enhancement panels are included so the complete source content is reviewable offline.\n'
    files=[ROOT/'index.html',ROOT/'projects/index.html',ROOT/'projects/fire-incidents.html',ROOT/'projects/retailiq.html',ROOT/'projects/transitpulse.html',ROOT/'projects/archive.html',ROOT/'notes.html',ROOT/'resume.html',ROOT/'404.html']
    for file in files:
        p=MarkdownContent();p.feed(file.read_text(encoding='utf-8'))
        text=re.sub(r'\n[ \t]*\n(?:[ \t]*\n)+','\n\n',''.join(p.lines))
        content+='\n\n---\n\n## Page: '+file.relative_to(ROOT).as_posix()+'\n'+text.strip()+'\n'
    (OUT/'Final_Website_Content.md').write_text(content,encoding='utf-8')
