"""Small, fully embedded review for the final portrait/icon/diagram refinements."""
from pathlib import Path
from html import escape
import json,base64,hashlib,shutil,zipfile,subprocess
from PIL import Image
import pymupdf as fitz
from package_review import ReviewPDF,fonts

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'Pranathi_Final_Refinements_Review';SHOTS=OUT/'screenshots'
qa=json.loads((OUT/'Interaction_Results.json').read_text())
browser=json.loads((ROOT/'.review/live-browser-checks.json').read_text())
axe=json.loads((ROOT/'.review/live-accessibility.json').read_text())
assert len(qa['screenshots'])==50 and len(qa['transitions'])==216
assert not qa['errors'] and not browser['failures'] and not any(x['violations'] for x in axe)
static=json.loads(subprocess.check_output(['python','scripts/validate.py','--root','build'],cwd=ROOT,text=True))
assert not static['failures']
for name in ['public/self_img.png','public/KPranathi_Resume.pdf','public/Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf']:
    assert subprocess.check_output(['git','show','1050d57:'+name],cwd=ROOT)==(ROOT/name).read_bytes()
assert (ROOT/'CNAME').read_text().strip()=='kpranathi.in'
summary='''# Final visual and interactive refinements

The approved ivory/plum composition, Manrope typography, professional content, resume, project pages and SEO metadata are preserved.

- Portrait: the owner requested the original behavior after reviewing the dark treatment. All portrait styling, photographs and web derivatives are retained as before; neither the trial frame nor rejected background-removal derivatives are published.
- Appearance control: matching local 24x24 outline moon/sun SVGs, 1.65px rounded strokes, currentColor. Both retain the existing button dimensions, keyboard support and saved/system appearance behavior.
- Hero socials: compact recognizable LinkedIn/GitHub SVG icons with secondary labels and a quiet divider; existing destinations preserved.
- Lakehouse: six independent concepts share one selected-node state. The three medallion layers retain 01/03, 02/03 and 03/03. Source Files, SQL Analytics and Delta Lake use contextual indicators. Examples remain Sample data; they are educational concepts rather than claims about project implementation.
- Root cause: old connectors used unrelated paths outside the moving layer groups. New flow relationships reference anchor circles attached to their actual layer groups. Each animation frame reads the rendered transforms and updates the shared orthogonal routes. The storage spine spans all three Delta-table layers and is separate from the four transformation/output edges. The former orphaned Gold line is removed structurally.
- Interaction: visible layer faces and text, source icons, analytics and the Delta label/enlarged storage spine support pointer, touch and keyboard input. Reduced-motion preferences remove elevation. Silver has real incoming and outgoing relationships; SQL output and storage routes do not intersect their labels.

No production, execution or benchmark claim has been added. No SEO optimization, domain change or infrastructure migration is part of this refinement.
'''
(OUT/'Change_Summary.md').write_text(summary,encoding='utf-8')
maximum=max(x['maximumAnchorError'] for x in qa['geometry'])
report=f'''# Final QA report - 10 December 2026

- Build: {static['html_pages']} pages; {static['local_references_checked']} local references; zero failures.
- Responsive: {len(browser['routes'])} route/width/theme checks; zero overflow, broken images or console errors.
- Accessibility: {len(axe)} axe runs across light/dark desktop/mobile; zero detected violations. Automated checks do not certify full screen-reader conformance.
- Six-node regression: {len(qa['transitions'])} directed transitions; {len(qa['geometry'])} rendered geometry/state checks, including mid-animation and settled views. Maximum measured anchor error: {maximum:.6f} SVG units.
- Every node was checked by real pointer input and mobile/tablet touch, Enter/Space keyboard activation, selected-state/pagination/sample/technology synchronization and theme switching while selected. The enlarged Delta connector target was also tested directly.
- Actual rendered flow paths were checked against label bounds and the 560x470 canvas. No detached endpoint, clipped path or line/label collision was detected. Visual review covers all six light/dark states at desktop, tablet and mobile widths.
- No-JavaScript static diagram and text remain readable. Reduced motion, theme persistence, source-code architecture tabs, resume download and navigation are covered by the existing interaction suite.
- Original portraits, approved resume and exact CNAME are preserved. The refinement includes no private documents or research archives.
- Portable review: 50 original PNGs, two browser-captured GIFs, this report, raw browser/axe/interaction JSON, embedded PDF and standalone offline HTML.

The portrait is unchanged at the owner’s latest request; no altered face, cutout or new frame is published. LinkedIn/LeetCode restrict automated external checks; personal certification URLs have not been invented. Full real-device Safari and assistive-technology certification remain outside these local tests.
'''
(OUT/'Final_QA_Report.md').write_text(report,encoding='utf-8')
(OUT/'QA_Results.json').write_text(json.dumps({'static':static,'responsive':browser,'accessibility':axe},indent=2))
shutil.copyfile(ROOT/'.review/final-interaction-results.json',OUT/'Existing_Interaction_Results.json')
records=OUT/'recordings';records.mkdir(exist_ok=True)
for prefix,name,duration in [('layer','Lakehouse_Interaction.gif',330),('theme','Theme_Switching.gif',600)]:
    frames=[Image.open(p).convert('RGB') for p in sorted((ROOT/'.review/refinement-frames').glob(prefix+'-*.png'))]
    for im in frames:im.thumbnail((900,900))
    frames[0].save(records/name,save_all=True,append_images=frames[1:],duration=duration,loop=0,optimize=True)
fonts();pdf=ReviewPDF(OUT/'Pranathi_Final_Refinements_Review.pdf',footer='10 December 2026 / Live website verification / kpranathi.in')
pdf.page('Final polish. The approved identity, preserved.','Portrait / icons / six-node lakehouse')
y=pdf.paragraph('Pranathi Kotra - kpranathi.in',size=25)
y=pdf.paragraph('A focused refinement of the existing portfolio. The visual foundation, content, resume and metadata remain unchanged. The portrait retains its previous appearance; the diagram now has six coordinated concepts and geometry that follows the real rendered anchors.',y=y,size=20)
pdf.paragraph(f'50 original PNGs and two sampled browser recordings. {len(qa["transitions"])} directed transitions, {len(qa["geometry"])} geometry checks, {len(browser["routes"])} responsive checks and {len(axe)} accessibility runs passed. The standalone HTML and all original files are included in the ZIP.',y=y,size=20)
def pair(title,left,right):
    pdf.page(title,'Light and dark comparison')
    for i,name in enumerate([left,right]):
        im=Image.open(SHOTS/name);w=min(500,im.width*2);h=im.height*w/im.width
        if h>690:w*=690/h;h=690
        pdf.image(im,50+i*550+(500-w)/2,770-h,w,h)
pair('Portrait / original appearance retained','portrait-about-light.png','portrait-about-dark.png')
pdf.page('Navigation icons and secondary social links','Matching SVG language / unchanged destinations')
for row,prefix in enumerate(['theme-toggle','social-links','portrait-hero']):
    for i,theme in enumerate(['light','dark']):
        im=Image.open(SHOTS/f'{prefix}-{theme}.png');w=min(480,im.width*2);h=im.height*w/im.width
        if h>150:w*=150/h;h=150
        pdf.image(im,50+i*550,740-row*210-h,w,h)
for key in ['source','bronze','silver','gold','analytics','delta']:pair('Lakehouse / '+key.title(),f'lakehouse-{key}-desktop-light.png',f'lakehouse-{key}-desktop-dark.png')
for appearance in ['light','dark']:
    pdf.single(SHOTS/f'hero-desktop-{appearance}.png','Complete desktop hero / '+appearance)
    pdf.tiles_for(SHOTS/f'hero-mobile-{appearance}.png','Complete mobile hero / '+appearance)
pdf.page('QA and remaining limits','Measured local checks')
pdf.paragraph(report.split('\n\n',1)[1].replace('- ',''),size=16)
meta=pdf.save();shutil.copyfile(pdf.path,ROOT/pdf.path.name)
cards=[]
for name in qa['screenshots']:
    uri='data:image/png;base64,'+base64.b64encode((SHOTS/name).read_bytes()).decode()
    cards.append(f'<details><summary>{escape(name)}</summary><img class="expand" src="{uri}" alt="{escape(name)}" loading="lazy" tabindex="0" role="button" aria-label="Expand {escape(name)}"></details>')
gifs=''.join('<h3>'+name+'</h3><img src="data:image/gif;base64,'+base64.b64encode((records/name).read_bytes()).decode()+'" alt="Browser interaction recording">' for name in ['Lakehouse_Interaction.gif','Theme_Switching.gif'])
html='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Final portfolio refinements</title><style>body{font:16px/1.7 system-ui;margin:auto;padding:40px;max-width:1150px;background:#f8f7f4;color:#211d35}a{color:#6f559f}img{max-width:100%;height:auto}details{border-top:1px solid #dcd8e0;padding:14px 0}summary{cursor:pointer}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f0edf4;padding:25px}nav{display:flex;gap:25px;flex-wrap:wrap}</style><h1>Final portfolio refinements</h1><p>Open directly without a server or internet connection. Expand a screenshot; select its image to open the full-resolution embedded original.</p><nav><a href="#changes">Changes</a><a href="#shots">Screenshots</a><a href="#recordings">Recordings</a><a href="#qa">QA</a></nav><section id="changes"><h2>Change summary</h2><pre>'+escape(summary)+'</pre></section><section id="shots"><h2>50 original screenshots</h2>'+''.join(cards)+'</section><section id="recordings"><h2>Working interactions</h2>'+gifs+'</section><section id="qa"><h2>Final QA</h2><pre>'+escape(report)+'</pre></section></html>'
html=html.replace('</style>','dialog{max-width:96vw;max-height:94vh;overflow:auto;border:1px solid #6f559f}dialog img{max-width:none;width:auto;height:auto}dialog button{position:sticky;top:0}</style>')
html=html.replace('</html>','''<dialog id="zoom"><button type="button">Close</button><img alt="Original-resolution screenshot"></dialog><script>const z=document.getElementById('zoom');let trigger;document.querySelectorAll('.expand').forEach(i=>{function show(){trigger=i;z.querySelector('img').src=i.src;z.showModal();z.querySelector('button').focus();}i.addEventListener('click',show);i.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();show();}});});z.querySelector('button').onclick=()=>z.close();z.addEventListener('close',()=>trigger?.focus());</script></html>''')
assert '127.0.0.1' not in html and 'localhost' not in html
(OUT/'Offline_Review.html').write_text(html,encoding='utf-8')
doc=fitz.open(pdf.path);assert sum(len(p.get_images()) for p in doc)>15
render=ROOT/'.review/refinement-pdf-render';render.mkdir(exist_ok=True)
for i,p in enumerate(doc):p.get_pixmap(matrix=fitz.Matrix(.65,.65)).save(render/f'{i+1:02d}.png')
files=[p for p in OUT.rglob('*') if p.is_file() and p.name not in ['Inventory.json','Inventory.md']]
inventory=[{'path':str(p.resolve()),'relative_path':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(files)]
(OUT/'Inventory.json').write_text(json.dumps(inventory,indent=2))
(OUT/'Inventory.md').write_text('# Complete inventory\n\n'+''.join('- `'+x['path']+'` - '+str(x['bytes'])+' bytes\n' for x in inventory))
archive=ROOT/'Pranathi_Final_Refinements_Review.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in OUT.rglob('*'):
        if p.is_file():z.write(p,OUT.name+'/'+p.relative_to(OUT).as_posix())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for p in OUT.rglob('*'):
        if p.is_file():assert z.read(OUT.name+'/'+p.relative_to(OUT).as_posix())==p.read_bytes()
    assert sum('/screenshots/' in n and n.endswith('.png') for n in z.namelist())==50
    assert sum(n.endswith('.gif') for n in z.namelist())==2
    count=len(z.namelist())
print(json.dumps({'archive':str(archive),'bytes':archive.stat().st_size,'files':count,'pdf_pages':len(doc),'screenshots':50,'gifs':2,'crc_and_byte_verification':True},indent=2))
