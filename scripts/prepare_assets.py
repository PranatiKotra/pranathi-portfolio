"""Prepare web assets without modifying original files."""
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools import subset
import shutil, hashlib, json
import fitz

root = Path(__file__).resolve().parents[1]
source = Path(r'C:\Users\vssva\OneDrive\Desktop\me\pranathi_resume\refined\Pranathi_Kotra_Resume.pdf')
assets = root/'public'
shutil.copyfile(source, assets/'Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf')
shutil.copyfile(root/'.review/sources/pranathi-portfolio/CNAME', root/'CNAME')
image = Image.open(assets/'self_img.png').convert('RGB')
for width in (360,720):
    image.resize((width,round(image.height*width/image.width)),Image.Resampling.LANCZOS).save(assets/f'pranathi-{width}.webp',quality=86)
for i,weight in enumerate((400,500,600,700,800)):
    font = TTFont(assets/f'fonts/manrope-{i}.ttf')
    opt = subset.Options(); opt.flavor='woff'
    sub = subset.Subsetter(options=opt)
    sub.populate(unicodes=list(range(32,383))+[0x2013,0x2018,0x2019,0x201c,0x201d,0x2192,0x2197,0x2190,0x00b7])
    sub.subset(font); font.flavor='woff'; font.save(assets/f'fonts/manrope-{weight}.woff')
for name in ['KPranathi_Resume.pdf','Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf']:
    doc=fitz.open(assets/name)
    doc[0].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(root/'.review'/f'{name}.png')
    print(name,'pages:',len(doc),'bytes:',(assets/name).stat().st_size)
print('Prepared optimized portraits, local fonts, canonical resume and original remote CNAME.')
