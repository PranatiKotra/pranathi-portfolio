"""Verify offline artifacts and render every PDF page for visual QA."""
from pathlib import Path
from io import BytesIO
import json,base64,re,zipfile,hashlib
from PIL import Image,ImageDraw,ImageFont
import pymupdf as fitz

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'Pranathi_Portfolio_Offline_Review'
RENDER=ROOT/'.review/pdf-render';RENDER.mkdir(parents=True,exist_ok=True)
summary={'pdfs':[],'html':{},'archives':[]}
for name in ['Pranathi_Portfolio_Final_Review.pdf','Pranathi_Portfolio_Visual_Review.pdf']:
    doc=fitz.open(ROOT/name);count=0;pages=[]
    for i,page in enumerate(doc):
        images=len(page.get_images(full=True));count+=images
        assert page.get_text().strip(),f'No text on {name} page {i+1}'
        png=RENDER/f'{name[:-4]}-{i+1:03d}.png'
        page.get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False).save(png)
        pages.append(png)
    assert count>10,'PDF does not embed screenshots'
    font=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',15)
    for offset in range(0,len(pages),12):
        sheet=Image.new('RGB',(1560,1280),'#dedbe3');d=ImageDraw.Draw(sheet)
        for j,png in enumerate(pages[offset:offset+12]):
            im=Image.open(png);im.thumbnail((375,375));x=(j%4)*390;y=(j//4)*425
            d.text((x+8,y+5),f'Page {offset+j+1}',font=font,fill='black');sheet.paste(im,(x+7,y+30))
        sheet.save(RENDER/f'{name[:-4]}-sheet-{offset//12+1}.jpg',quality=90)
    summary['pdfs'].append({'file':name,'pages':len(doc),'embedded_image_references':count,'rendered_pages':len(pages)})
    for n in [0,2,len(doc)-1]:
        doc[n].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(RENDER/f'{name[:-4]}-detail-{n+1}.png')

mapping=json.loads((OUT/'PDF_Screenshot_Map.json').read_text())
by_source={}
for tile in mapping['tiles']:by_source.setdefault(tile['source'],[]).append(tile)
for source,tiles in by_source.items():
    tiles.sort(key=lambda t:t['start']);assert tiles[0]['start']==0
    for previous,current in zip(tiles,tiles[1:]):assert current['start']<=previous['end'],f'Missing screenshot rows: {source}'
    assert tiles[-1]['end']==tiles[-1]['height'],f'Truncated screenshot sequence: {source}'

html=(OUT/'Pranathi_Portfolio_Offline_Review.html').read_text(encoding='utf-8')
assert 'localhost' not in html and '127.0.0.1' not in html
assert not re.search(r'(?:src|href)=[\"\'](?:https?:)?//',html)
embedded=re.findall(r'src="data:image/png;base64,([A-Za-z0-9+/=]+)"',html)
expected=len(json.loads((OUT/'screenshot-manifest.json').read_text()))
assert len(embedded)==expected+4
hashes=[]
for data in embedded:
    blob=base64.b64decode(data);Image.open(BytesIO(blob)).verify();hashes.append(hashlib.sha256(blob).hexdigest())
files=list((OUT/'screenshots').glob('*.png'));assert len(files)==expected
for file in files:
    Image.open(file).verify()
    assert hashlib.sha256(file.read_bytes()).hexdigest() in hashes,f'Image not embedded: {file.name}'
summary['html']={'embedded_pngs':len(embedded),'original_pngs':len(files),'all_pngs_embedded_byte_identical':True,'external_resource_attributes':0,'server_addresses':0}
gifs=re.findall(r'src="data:image/gif;base64,([A-Za-z0-9+/=]+)"',html)
assert len(gifs)==2
for data in gifs:assert Image.open(BytesIO(base64.b64decode(data))).n_frames>1
summary['html']['embedded_animated_gifs']=len(gifs)

required={f'{i:02d}-{name}.png' for i,name in enumerate(['before-desktop','after-desktop-hero','after-desktop-full','before-mobile','after-mobile-hero','after-mobile-full','dark-mode','fire-case-study','certifications-and-experience','resume-page','project-gallery','visual-comparison'],1)}
assert required=={p.name for p in (ROOT/'portfolio_visual_review').glob('*.png')}
for name in ['Pranathi_Portfolio_Offline_Review.zip','Pranathi_Portfolio_Visual_Review.zip']:
    with zipfile.ZipFile(ROOT/name) as archive:
        assert archive.testzip() is None
        names=archive.namelist()
        assert all(not any(part in ['node_modules','.git','.review','.env','pranathi_knowledge','pranathi_resume'] for part in Path(n).parts) for n in names)
        assert all(not re.search(r'future.*resume|\.env(?:\.|$)|offer.letter|payslip|session.auth',n,re.I) for n in names)
        summary['archives'].append({'file':name,'entries':len(names),'crc_ok':True,'excluded_private_paths':True})
assert (ROOT/'CNAME').read_text().strip()=='kpranathi.in'
for name in ['public/self_img.png','public/KPranathi_Resume.pdf']:
    assert (ROOT/name).read_bytes()==(ROOT/'.review/original'/name).read_bytes()
summary['preservation']={'CNAME_unchanged':True,'original_photo_unchanged':True,'original_resume_unchanged':True,'PDF_screenshot_rows_complete':True}
(ROOT/'.review/package-verification.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
