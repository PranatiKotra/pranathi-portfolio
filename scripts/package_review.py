"""Build portable review PDFs, a fully embedded HTML, manifests and two ZIPs.

Run after capture_offline.mjs, the final build/QA, and both Lighthouse runs.
Review artifacts are ignored by Git and never enter the deployment build.
"""
from pathlib import Path
from html import escape
from io import BytesIO
import base64,json,math,shutil,hashlib,zipfile,re
from PIL import Image,ImageDraw,ImageFont,ImageStat
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as PDFTTFont
from reportlab.lib.utils import ImageReader
from fontTools.ttLib import TTFont
from review_documents import write_documents,website_markdown,ROOT,OUT
from final_review_documents import update_final_documents

SHOTS=OUT/'screenshots';VISUAL=ROOT/'portfolio_visual_review'
TEMP=ROOT/'.review/pdf-work';TEMP.mkdir(parents=True,exist_ok=True)
SIZES=(1152,900)
INK='#211D35';ACCENT='#6F559F';IVORY='#F8F7F4';MUTED='#625C70'

def normalized(text):
    return text.replace('–','-').replace('—','-').replace('’',"'").replace('“','"').replace('”','"').replace('↗','').replace('→','to')

def fonts():
    for weight in [400,600,700]:
        font=TTFont(ROOT/f'public/fonts/manrope-{weight}.woff');font.flavor=None
        dest=TEMP/f'manrope-{weight}.ttf';font.save(dest)
        pdfmetrics.registerFont(PDFTTFont(f'Manrope{weight}',str(dest)))

class ReviewPDF:
    def __init__(self,path,footer='10 December 2026 / Offline review / Not published'):
        self.path=path;self.footer=footer;self.c=canvas.Canvas(str(path),pagesize=SIZES,pageCompression=1)
        self.c.setTitle(path.stem.replace('_',' '));self.c.setAuthor('Pranathi Kotra - portfolio review')
        self.page_count=0;self.tiles=[];self.titles=[]
    def page(self,title,kicker='Visual and professional review'):
        if self.page_count:self.c.showPage()
        self.page_count+=1;self.titles.append(title)
        c=self.c;c.setFillColor(HexColor(IVORY));c.rect(0,0,*SIZES,fill=1,stroke=0)
        c.setFillColor(HexColor(ACCENT));c.setFont('Manrope600',10)
        c.drawString(50,865,'PRANATHI KOTRA / PORTFOLIO REVIEW')
        c.setFillColor(HexColor(MUTED));c.setFont('Manrope400',9);c.drawRightString(1102,865,normalized(kicker))
        style=ParagraphStyle('heading',fontName='Manrope600',fontSize=30,leading=38,textColor=HexColor(INK))
        para=Paragraph(escape(normalized(title)),style);_,h=para.wrap(1052,90);para.drawOn(c,50,813-h+30)
        c.setStrokeColor(HexColor('#DCD5EF'));c.line(50,46,1102,46)
        c.setFont('Manrope400',9);c.setFillColor(HexColor(MUTED));c.drawString(50,27,self.footer)
        c.drawRightString(1102,27,f'{self.page_count:02d}')
        key=f'page-{self.page_count}';c.bookmarkPage(key);c.addOutlineEntry(normalized(title),key,level=0,closed=True)
    def paragraph(self,text,x=50,y=735,width=980,size=17):
        style=ParagraphStyle('body',fontName='Manrope400',fontSize=size,leading=size*1.65,textColor=HexColor(INK),spaceAfter=12)
        para=Paragraph(escape(normalized(text)).replace('\n','<br/>'),style)
        _,height=para.wrap(width,1000);para.drawOn(self.c,x,y-height)
        return y-height-20
    def image(self,image,x,y,width,height):
        if isinstance(image,Path):image=Image.open(image).convert('RGB')
        self.c.drawImage(ImageReader(image),x,y,width,height,mask='auto')
    def single(self,file,title,width=1052):
        self.page(title)
        im=Image.open(file);scale=min(width/im.width,725/im.height)
        w,h=im.width*scale,im.height*scale
        self.image(im,50+(1052-w)/2,73+(725-h),w,h)
        self.c.setFont('Manrope400',8);self.c.setFillColor(HexColor(MUTED));self.c.drawString(50,56,file.name)
    def tiles_for(self,file,title,width=1052,limit=None):
        im=Image.open(file).convert('RGB');scale=width/im.width
        # Do not enlarge desktop images. Mobile pages remain at one point per source pixel.
        scale=min(scale,1);width=im.width*scale;maximum=math.floor(725/scale)
        ranges=[];start=0;probe=im.resize((120,im.height))
        count=max(1,math.ceil((im.height-28)/(maximum-28)))
        while start<im.height:
            remaining=count-len(ranges)
            end=min(im.height,start+maximum,start+math.ceil((im.height-start+max(0,remaining-1)*28)/max(1,remaining)))
            if end<im.height:
                # Prefer a quiet row before the limit; overlap preserves any split line.
                candidates=range(max(end-55,start+1),end+1)
                end=min(candidates,key=lambda r:sum(ImageStat.Stat(probe.crop((0,r-1,120,r))).var)+(end-r)*.3)
            ranges.append((start,end))
            if end==im.height:break
            start=end-28
        selected=ranges if limit is None else ranges[:limit]
        for idx,(start,end) in enumerate(selected):
            self.page(f'{title} / {idx+1:02d} of {len(ranges):02d}','Readable continuation / original screenshot pixels')
            crop=im.crop((0,start,im.width,end));h=crop.height*scale
            self.image(crop,50+(1052-width)/2,798-h,width,h)
            caption=f'{file.name} / source rows {start}-{end} of {im.height}; adjacent panels overlap, with no missing rows.'
            self.c.setFillColor(HexColor(MUTED));self.c.setFont('Manrope400',8);self.c.drawString(50,56,caption)
            self.tiles.append({'page':self.page_count,'source':file.name,'start':start,'end':end,'height':im.height,'source_width':im.width,'display_scale':scale})
    def mobile_full(self,file,title):
        im=Image.open(file).convert('RGB');step=700;overlap=28
        ranges=[];start=0;probe=im.resize((120,im.height))
        count=max(1,math.ceil((im.height-overlap)/(step-overlap)))
        while start<im.height:
            remaining=count-len(ranges)
            end=min(start+step,im.height,start+math.ceil((im.height-start+max(0,remaining-1)*overlap)/max(1,remaining)))
            if end<im.height:
                end=min(range(max(start+300,end-110),end+1),key=lambda r:sum(ImageStat.Stat(probe.crop((0,r-1,120,r))).var)+(end-r)*.2)
            ranges.append((start,end))
            if end==im.height:break
            start=end-overlap
        for offset in range(0,len(ranges),2):
            self.page(f'{title} / panels {offset+1}-{min(offset+2,len(ranges))} of {len(ranges)}','Full mobile page / readable vertical segments')
            for col,(start,end) in enumerate(ranges[offset:offset+2]):
                crop=im.crop((0,start,im.width,end));x=136+col*490
                self.image(crop,x,795-crop.height,crop.width,crop.height)
                self.c.setFont('Manrope400',8);self.c.setFillColor(HexColor(MUTED));self.c.drawString(x,67,f'Original rows {start}-{end} of {im.height}')
                self.tiles.append({'page':self.page_count,'source':file.name,'start':start,'end':end,'height':im.height,'source_width':im.width,'display_scale':1})
    def comparison(self,device='desktop'):
        self.page(f'{device.title()} hero / before and after','Comparison views / detailed originals follow')
        for idx,(file,label) in enumerate([(f'original-{device}-hero.png','Original'),(f'home-{device}-light-hero.png','Refined')]):
            im=Image.open(SHOTS/file);scale=min(502/im.width,620/im.height);w,h=im.width*scale,im.height*scale;x=50+idx*550
            self.c.setFillColor(HexColor(ACCENT));self.c.setFont('Manrope600',13);self.c.drawString(x,770,label)
            self.image(im,x+(502-w)/2,745-h,w,h)
        self.paragraph('The refinement introduces a named portrait treatment, clearer professional positioning and more immediate credibility. The original photograph is retained. Comparisons show composition; subsequent pages preserve readable detail.',y=119,size=12,width=1035)
    def cover(self,data,complete):
        self.page('A human voice.\nInteractive architecture.','Executive assessment')
        y=730
        y=self.paragraph('Pranathi Kotra\nData Engineering / Azure Databricks / Analytics',y=y,size=25,width=470)
        y=self.paragraph('Final refinement: natural first-person content, directly selectable isometric layers, synchronized architecture nodes and a consistent system-aware light/dark appearance. The approved visual foundation is preserved.',y=y,size=17,width=470)
        y=self.paragraph('Decision: ready for independent visual assessment. Owner approval remains required. No production push, merge or deployment has occurred.',y=y,size=17,width=470)
        self.image(Image.open(SHOTS/'home-desktop-light-hero.png'),570,355,532,369.4)
        self.paragraph('What is included',x=570,y=310,size=20,width=510)
        self.paragraph(('Complete screenshot sequences at readable scale, all project pages, mobile/tablet/dark views, technical findings, QA and a deployment-readiness assessment.' if complete else 'Selected high-resolution screenshots, before/after comparisons, design rationale and remaining improvements. The complete offline package carries the exhaustive page-by-page evidence.'),x=570,y=265,size=15,width=510)
        self.paragraph(f'{len(data["qa"]["routes"])} responsive checks passed / {len(data["axe"])} accessibility runs / {data["static"]["local_references_checked"]} local references validated.\nThe standalone HTML embeds all {len(list(SHOTS.glob("*.png")))} source PNG screenshots and two browser-captured GIFs.',y=127,size=13,width=1050)
    def findings(self,data):
        self.page('Measured quality. Explicit limits.','Final deployment readiness assessment')
        y=self.paragraph('Lighthouse local lab results',size=23)
        for device in ['mobile','desktop']:
            s=data['scores'][device];m=s['metrics']
            text=f'{device.title()}: performance {s["scores"]["performance"]}; accessibility {s["scores"]["accessibility"]}; best practices {s["scores"]["best-practices"]}; SEO {s["scores"]["seo"]}. LCP {m["largest-contentful-paint"]/1000:.2f}s; TBT {m["total-blocking-time"]:.1f}ms; CLS {m["cumulative-layout-shift"]:.4f}.'
            y=self.paragraph(text,y=y,size=17)
        y=self.paragraph('These single local lab runs are not field Core Web Vitals. No field INP or production CDN behavior is claimed. Automated accessibility checks found no detected violations; they do not establish complete assistive-technology conformance.',y=y,size=15)
        y=self.paragraph('Remaining improvements',y=y-8,size=23)
        y=self.paragraph('Personal Microsoft and Claude verification URLs remain pending. Fire Incident needs reproducibility, quality/recovery tests and executed DLT/deployment evidence; all eight backlog items are documented separately. RetailIQ and TransitPulse are explicitly planned. Production routing, HTTPS, caching and share previews require verification after an approved deployment.',y=y,size=16)
        y=self.paragraph('Publication gate',y=y-8,size=23)
        self.paragraph('Keep the current redesign branch, original assets, CNAME and Pages conventions. Obtain explicit owner approval, then use the existing reviewed GitHub Pages process. The portable package contains no private employer documents, planning resume, research archive, secrets, environment files or dependency directory.',y=y,size=16)
    def save(self):
        self.c.save();return {'pages':self.page_count,'tiles':self.tiles,'titles':self.titles}

def animations():
    target=OUT/'recordings';target.mkdir(exist_ok=True)
    for prefix,name in [('layer','Lakehouse_Layer_Interaction.gif'),('theme','Theme_Switching.gif')]:
        frames=[]
        for path in sorted((ROOT/'.review/animation-frames').glob(prefix+'-*.png')):
            image=Image.open(path).convert('RGB');image.thumbnail((960,850))
            frames.append(image.convert('P',palette=Image.Palette.ADAPTIVE,colors=128))
        assert len(frames)==16
        frames[0].save(target/name,save_all=True,append_images=frames[1:],duration=200,loop=0,disposal=2,optimize=False)

def visual_files():
    VISUAL.mkdir(exist_ok=True)
    mapping={
      '01-before-desktop.png':'original-desktop-full.png','02-after-desktop-hero.png':'home-desktop-light-hero.png',
      '03-after-desktop-full.png':'home-desktop-light-full.png','04-before-mobile.png':'original-mobile-full.png',
      '05-after-mobile-hero.png':'home-mobile-light-hero.png','06-after-mobile-full.png':'home-mobile-light-full.png',
      '07-dark-mode.png':'home-desktop-dark-full.png','08-fire-case-study.png':'fire-case-study-desktop-light-full.png',
      '10-resume-page.png':'resume-desktop-light-full.png','11-project-gallery.png':'project-gallery-desktop-light-full.png'}
    for dest,src in mapping.items():shutil.copyfile(SHOTS/src,VISUAL/dest)
    font=ImageFont.truetype(str(TEMP/'manrope-600.ttf'),24)
    sections=[Image.open(SHOTS/f'section-{name}-desktop-light.png').convert('RGB') for name in ['experience','certifications']]
    joined=Image.new('RGB',(1440,sum(im.height for im in sections)+100),IVORY);draw=ImageDraw.Draw(joined)
    draw.text((30,15),'Professional experience and credentials / two genuine section captures',font=font,fill=INK)
    top=65
    for im in sections:joined.paste(im,(0,top));top+=im.height
    joined.save(VISUAL/'09-certifications-and-experience.png')
    images=[Image.open(SHOTS/f).convert('RGB') for f in ['original-desktop-hero.png','home-desktop-light-hero.png']]
    result=Image.new('RGB',(2912,1060),'#EAE6EF');draw=ImageDraw.Draw(result)
    for idx,(im,title) in enumerate(zip(images,['Before','After'])):draw.text((idx*1472+20,15),title,font=font,fill=INK);result.paste(im,(idx*1472,60))
    result.save(VISUAL/'12-visual-comparison.png')

def pdfs(data):
    full=ReviewPDF(OUT/'Pranathi_Portfolio_Final_Review.pdf');full.cover(data,True);full.comparison()
    full.single(SHOTS/'home-desktop-light-hero.png','Desktop hero / personal and professional')
    full.tiles_for(SHOTS/'home-desktop-light-full.png','Complete desktop homepage')
    full.comparison('mobile');full.mobile_full(SHOTS/'home-mobile-light-full.png','Complete mobile homepage')
    full.single(SHOTS/'home-tablet-light-hero.png','Tablet / deliberately composed at 768px')
    full.tiles_for(SHOTS/'section-experience-tablet-light.png','Tablet / experience layout',width=768)
    full.single(SHOTS/'home-desktop-dark-hero.png','Dark appearance / consistent plum surfaces')
    full.single(SHOTS/'navigation-mobile-dark.png','Mobile navigation / dark appearance')
    full.single(SHOTS/'fire-interaction-streaming.png','Interactive code explorer / streaming path')
    full.single(SHOTS/'fire-interaction-dlt.png','Interactive code explorer / DLT definitions')
    for name,title in [('experience','Professional experience'),('skills','Technical competencies'),('certifications','Credentials and issuer artwork'),('about','About / existing portrait'),('contact','Contact / email-draft interaction')]:
        full.tiles_for(SHOTS/f'section-{name}-desktop-light.png',title)
    for name,title in [('project-gallery','Work index / evidence categories'),('fire-case-study','Fire Incident / complete case study'),('retailiq-planned','RetailIQ / explicitly planned'),('transitpulse-concept','TransitPulse / concept only'),('engineering-notes','Engineering notes'),('resume','Web-readable resume'),('academic-archive','Academic project archive')]:
        full.tiles_for(SHOTS/f'{name}-desktop-light-full.png',title)
    full.page('Design rationale / typography and palette','Editorial direction, not a template skin')
    y=full.paragraph('Personal first, technical second. The compact genuine portrait makes the owner recognizable without competing with the lakehouse illustration. The fuller portrait remains in About.',size=20)
    y=full.paragraph('The hierarchy separates four kinds of evidence: implemented learning-project source, professional analytics, planned lab concepts and academic archive. Planned work is collapsed on the homepage and clearly classified in the work index.',y=y,size=20)
    y=full.paragraph('Manrope provides a clear contemporary voice. Plum typography and restrained lavender provide contrast on ivory, with shared 4px corners, editorial spacing and low motion. The SVG is a conceptual illustration, never a fake result.',y=y,size=19)
    for idx,(label,color) in enumerate([('Ivory','#F8F7F4'),('Plum','#211D35'),('Lavender','#6F559F'),('Soft violet','#DCD5EF'),('Muted','#625C70')]):
        x=50+idx*210;full.c.setFillColor(HexColor(color));full.c.rect(x,200,180,70,fill=1,stroke=0)
        full.c.setFillColor(HexColor(INK));full.c.setFont('Manrope600',12);full.c.drawString(x,175,label+' / '+color)
    for key in ['bronze','silver','gold']:
        full.page('Lakehouse / '+key.title()+' selected','Actual SVG selection / illustrative examples')
        for index,appearance in enumerate(['light','dark']):
            image=Image.open(SHOTS/f'lakehouse-{key}-desktop-{appearance}.png')
            scale=min(500/image.width,690/image.height);w,h=image.width*scale,image.height*scale
            x=50+index*550
            full.c.setFont('Manrope600',12);full.c.setFillColor(HexColor(ACCENT));full.c.drawString(x,776,appearance.title())
            full.image(image,x+(500-w)/2,752-h,w,h)
    for node in ['batch','stream','dlt','delta']:
        full.single(SHOTS/f'architecture-{node}-desktop-light.png','Architecture selection / '+node)
    full.single(SHOTS/'lakehouse-silver-mobile-dark.png','Mobile lakehouse / touch-selected Silver')
    full.single(SHOTS/'architecture-dlt-mobile-dark.png','Mobile architecture / declarative pipeline selection')
    full.page('Human content. Shared state. Consistent themes.','Final refinement findings')
    y=full.paragraph('The design foundation is unchanged. Public copy now explains the work directly, while detailed review records remain private. Missing project capabilities are gathered under Next steps rather than repeated across the visual hierarchy.',size=20)
    y=full.paragraph('Every lakehouse layer responds to pointer, touch and keyboard input. Layer state drives the title, description, technology labels, explicitly illustrative data, pagination and text controls. Architecture nodes and implementation tabs share the same state.',y=y,size=20)
    y=full.paragraph('A navigation Sun/Moon control follows system appearance on first visit, persists manual choices and applies them before rendering. SVG labels, fills, strokes and selected states use the same theme tokens. Real screenshots and issuer artwork keep their original colors.',y=y,size=20)
    full.paragraph('Final polish adds a quiet layer-selection instruction, Sample data labels, larger supporting text, explicit hover and touch feedback, and the existing architecture as a work-index thumbnail. Planned-project copy is shorter. The complete handoff is Pranathi_Portfolio_Final_Offline_Review.zip; the compact visual archive is a separate subset.',y=y,size=17)
    full.findings(data);full_meta=full.save()
    concise=ReviewPDF(VISUAL/'Pranathi_Portfolio_Visual_Review.pdf');concise.cover(data,False);concise.comparison()
    concise.single(SHOTS/'home-desktop-light-hero.png','Refined desktop hero')
    concise.comparison('mobile');concise.single(SHOTS/'home-mobile-light-hero.png','Refined mobile identity and message')
    concise.single(SHOTS/'home-tablet-light-hero.png','Tablet composition')
    concise.single(SHOTS/'home-desktop-dark-hero.png','Dark appearance')
    concise.tiles_for(SHOTS/'section-experience-desktop-light.png','Professional experience')
    concise.single(SHOTS/'section-certifications-desktop-light.png','Credentials / genuine issuer artwork')
    concise.single(SHOTS/'section-about-desktop-light.png','About / retained personal portrait')
    concise.tiles_for(SHOTS/'project-gallery-desktop-light-full.png','Work classification')
    concise.tiles_for(SHOTS/'fire-case-study-desktop-light-full.png','Fire case study / selected first views',limit=2)
    concise.single(ROOT/'public/fire-notebook-output.webp','Genuine historical notebook output')
    concise.findings(data);concise_meta=concise.save()
    shutil.copyfile(OUT/'Pranathi_Portfolio_Final_Review.pdf',ROOT/'Pranathi_Portfolio_Final_Review.pdf')
    shutil.copyfile(OUT/'Pranathi_Portfolio_Final_Review.pdf',ROOT/'Pranathi_Portfolio_Complete_Review.pdf')
    old=OUT/'Pranathi_Portfolio_Complete_Review.pdf'
    if old.exists():old.unlink()
    shutil.copyfile(VISUAL/'Pranathi_Portfolio_Visual_Review.pdf',ROOT/'Pranathi_Portfolio_Visual_Review.pdf')
    (OUT/'PDF_Screenshot_Map.json').write_text(json.dumps(full_meta,indent=2))
    (TEMP/'concise-map.json').write_text(json.dumps(concise_meta,indent=2))
    return full_meta,concise_meta

def embedded_html(data):
    manifest=json.loads((OUT/'screenshot-manifest.json').read_text())
    def embedded(file):return 'data:image/png;base64,'+base64.b64encode(file.read_bytes()).decode()
    cards=[]
    for i,item in enumerate(manifest):
        file=SHOTS/item['file'];im=Image.open(file);w,h=im.size
        cards.append(f'''<details class="capture" id="capture-{i}" data-device="{item['device']}" data-appearance="{item['appearance']}"><summary>{escape(item['page'].replace('-',' ').title())} / {item['device']} / {item['appearance']} / {item['kind']}</summary><p>{escape(item['file'])} · {w} × {h} pixels</p><button type="button" class="zoom">Open at original resolution</button><img loading="lazy" width="{w}" height="{h}" src="{embedded(file)}" alt="{escape(item['page'])} {item['device']} {item['appearance']} {item['kind']} capture"></details>''')
    sections=[]
    for name,title in [('Updated_Content_Audit.md','Updated public content audit'),('Interaction_Testing_Results.md','Interaction testing'),('Light_Dark_Theme_Comparison.md','Light and dark appearance'),('Design_System.md','Design system and rationale'),('Content_Verification_Report.md','Professional content verification'),('QA_Summary.md','Measured QA and remaining limits'),('Fire_Incident_Technical_Improvement_Backlog.md','Fire Incident technical backlog'),('Pranathi_Portfolio_Technical_Report.md','Complete technical report')]:
        sections.append(f'<section id="{name.split(".")[0]}"><h2>{title}</h2><pre class="report">{escape((OUT/name).read_text(encoding="utf-8"))}</pre></section>')
    toc='<a href="#comparison">Before and after</a><a href="#screenshots">All screenshots</a>'+''.join(f'<a href="#{name}">{label}</a>' for name,label in [('Updated_Content_Audit','Content audit'),('Interaction_Testing_Results','Interaction tests'),('Light_Dark_Theme_Comparison','Themes'),('Design_System','Design rationale'),('Content_Verification_Report','Content verification'),('QA_Summary','QA results'),('Fire_Incident_Technical_Improvement_Backlog','Engineering backlog'),('Pranathi_Portfolio_Technical_Report','Technical report')])
    comparison=[]
    for device in ['desktop','mobile']:
        comparison.append(f'<h3>{device.title()} hero</h3><div class="pair">'+''.join(f'<figure><figcaption>{label}</figcaption><img width="{Image.open(SHOTS/file).width}" height="{Image.open(SHOTS/file).height}" src="{embedded(SHOTS/file)}" alt="{device} {label} hero comparison"></figure>' for label,file in [('Original',f'original-{device}-hero.png'),('Refined',f'home-{device}-light-hero.png')])+'</div>')
    html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><title>Pranathi Kotra - Complete offline review</title><style>
*{box-sizing:border-box}html{scroll-behavior:smooth}body{font:16px/1.75 system-ui,sans-serif;background:#f8f7f4;color:#211d35;margin:0}.shell{max-width:1320px;margin:auto;padding:40px 30px}h1{font-size:clamp(35px,5vw,64px);line-height:1.15;letter-spacing:-2px;margin:25px 0}h2{font-size:32px;line-height:1.3}h3{font-size:23px}p{max-width:950px}a{color:#6f559f;text-underline-offset:4px}button,select{font:inherit;border:1px solid #b9accd;border-radius:4px;background:#fff;padding:9px 14px;cursor:pointer;color:#211d35}:focus-visible{outline:3px solid #6f559f;outline-offset:4px}nav{display:flex;gap:14px 25px;flex-wrap:wrap;border-block:1px solid #dcd5ef;padding:24px 0;margin:30px 0}section{margin-top:60px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:25px}figure{margin:0}figcaption{font-size:14px;margin:15px 0}img{width:100%;height:auto;border:1px solid #dcd5ef;display:block}.pair img{max-height:720px;object-fit:contain;object-position:top}.filters{display:flex;gap:20px;flex-wrap:wrap;margin:24px 0}.filters label{font-size:13px;display:flex;align-items:center;gap:12px}.capture{border-top:1px solid #dcd5ef;padding:18px 0}.capture summary{font-size:16px;cursor:pointer;font-weight:600}.capture p{font-size:12px;color:#625c70}.capture .zoom{margin:10px 0 20px}.capture>img{max-width:1200px}.report{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.9 system-ui,sans-serif;padding:28px;background:#f0edf4;border-radius:4px}.meta{color:#625c70;font-size:13px}.status{padding:20px 25px;background:#f0edf4;border-left:3px solid #6f559f}dialog{max-width:96vw;max-height:94vh;padding:15px;border:1px solid #6f559f;border-radius:4px;overflow:auto}dialog::backdrop{background:#211d35cc}dialog button{position:sticky;top:0;z-index:1;margin-bottom:12px}dialog img{max-width:none;width:auto;height:auto}footer{margin-top:50px;padding-top:25px;border-top:1px solid #dcd5ef}@media(max-width:640px){.shell{padding:25px 20px}.pair{grid-template-columns:1fr}.report{padding:18px;font-size:13px}h2{font-size:27px}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style></head><body><div class="shell"><p class="meta">10 December 2026 / Portable independent review / No publication</p><h1>Pranathi Kotra.<br>A clearer engineering story.</h1><p>This review is fully self-contained. All screenshots, styles and controls are embedded in this file. Open it directly without a server or internet connection. No essential findings depend on online material.</p><div class="status">The website is locally validated and ready for owner visual assessment. Production publication remains blocked pending explicit owner approval. Planned projects are clearly identified and personal credential URLs remain pending.</div><nav aria-label="Review table of contents">'''+toc+'''</nav><section id="comparison"><h2>Before and after</h2>'''+''.join(comparison)+'''</section><section id="screenshots"><h2>All 110 original-resolution screenshots</h2><p>Expand a capture, then open it at original resolution for detailed inspection. Full-page files retain all rows. Desktop, tablet and mobile; light and dark; every major page and homepage section are included.</p><div class="filters"><label>Viewport <select id="device"><option value="all">All viewports</option><option>desktop</option><option>tablet</option><option>mobile</option></select></label><label>Appearance <select id="appearance"><option value="all">All appearances</option><option>light</option><option>dark</option></select></label></div>'''+''.join(cards)+'''</section>'''+''.join(sections)+'''<footer><p>The original-resolution PNGs, PDFs, approved resume, source-backed content, design documentation and raw lab reports are also included as separate files in the archive. Public identity/contact details are intentional; private planning and employer documents are excluded.</p><a href="#">Back to top</a></footer></div><dialog id="viewer" aria-label="Original-resolution screenshot"><button type="button" id="close">Close screenshot</button><div id="zoom-content"></div></dialog><script>
const viewer=document.getElementById('viewer');let trigger;
document.querySelectorAll('.zoom').forEach(button=>button.addEventListener('click',()=>{trigger=button;const image=button.parentElement.querySelector('img').cloneNode();image.removeAttribute('loading');document.getElementById('zoom-content').replaceChildren(image);viewer.showModal();document.getElementById('close').focus();}));
document.getElementById('close').addEventListener('click',()=>viewer.close());viewer.addEventListener('close',()=>{document.getElementById('zoom-content').replaceChildren();trigger?.focus();});
function filter(){const device=document.getElementById('device').value,appearance=document.getElementById('appearance').value;document.querySelectorAll('.capture').forEach(el=>el.hidden=(device!=='all'&&el.dataset.device!==device)||(appearance!=='all'&&el.dataset.appearance!==appearance));}document.getElementById('device').addEventListener('change',filter);document.getElementById('appearance').addEventListener('change',filter);
</script></body></html>'''
    recordings='<section id="recordings"><h2>Working interactions / sampled browser recordings</h2><p>Captured from real controls in Chrome. These GIFs demonstrate behavior, not timing benchmarks.</p>'
    for name,label in [('Lakehouse_Layer_Interaction.gif','Lakehouse layer interaction'),('Theme_Switching.gif','Light and dark appearance switching')]:
        uri='data:image/gif;base64,'+base64.b64encode((OUT/'recordings'/name).read_bytes()).decode()
        recordings+=f'<details><summary>{label}</summary><img class="recording" src="{uri}" alt="{label}, sampled browser frames"></details>'
    recordings+='</section>'
    html=html.replace('<section id="screenshots">',recordings+'<section id="screenshots">')
    html=html.replace('All 110 original-resolution screenshots',f'All {len(manifest)} original-resolution screenshots')
    assert '127.0.0.1' not in html and 'localhost' not in html
    path=OUT/'Pranathi_Portfolio_Offline_Review.html';path.write_text(html,encoding='utf-8');shutil.copyfile(path,ROOT/path.name)

def inventory_and_zip():
    entries=[]
    for file in sorted(OUT.rglob('*')):
        if file.is_file() and file.name not in ['Artifact_Inventory.json','Artifact_Inventory.md']:
            entries.append({'path':file.relative_to(OUT).as_posix(),'bytes':file.stat().st_size,'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})
    (OUT/'Artifact_Inventory.json').write_text(json.dumps(entries,indent=2))
    (OUT/'Artifact_Inventory.md').write_text('# Complete artifact inventory\n\nAll paths are relative to this portable package.\n\n| File | Bytes |\n|---|---:|\n'+''.join(f'| `{x["path"]}` | {x["bytes"]:,} |\n' for x in entries),encoding='utf-8')
    for folder,name in [(OUT,'Pranathi_Portfolio_Offline_Review.zip'),(VISUAL,'Pranathi_Portfolio_Visual_Review.zip')]:
        with zipfile.ZipFile(ROOT/name,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
            for file in sorted(folder.rglob('*')):
                if file.is_file():archive.write(file,file.relative_to(ROOT))
    return entries

if __name__=='__main__':
    fonts();data=write_documents();website_markdown();animations();data=update_final_documents(ROOT,OUT,data);visual_files();full,concise=pdfs(data);embedded_html(data);entries=inventory_and_zip()
    result={'complete_pdf_pages':full['pages'],'concise_pdf_pages':concise['pages'],'screenshot_count':len(list(SHOTS.glob('*.png'))),'package_files':len(entries)+2,'artifacts':{name:(ROOT/name).stat().st_size for name in ['Pranathi_Portfolio_Offline_Review.zip','Pranathi_Portfolio_Visual_Review.zip','Pranathi_Portfolio_Final_Review.pdf','Pranathi_Portfolio_Visual_Review.pdf','Pranathi_Portfolio_Offline_Review.html','Pranathi_Portfolio_Technical_Report.md']}}
    (ROOT/'.review/package-summary.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
