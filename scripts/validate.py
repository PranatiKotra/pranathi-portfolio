"""Check the generated site and all local references without dependencies."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, argparse, hashlib, re

class Document(HTMLParser):
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.ids=[]; self.refs=[]; self.images=[]; self.h1=0; self.canonical=[]; self.title=0; self.labels=[]; self.svg_depth=0
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='svg':self.svg_depth+=1
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.refs.append(a['href'])
        if tag in ['img','script','source'] and a.get('src'):self.refs.append(a['src'])
        if tag=='link' and a.get('href'):
            if a.get('rel')=='canonical':self.canonical.append(a['href'])
            elif a.get('rel') in ['stylesheet','icon','preload']:self.refs.append(a['href'])
        if tag=='img':self.images.append(a)
        if tag=='h1':self.h1+=1
        if tag=='title' and not self.svg_depth:self.title+=1
    def handle_endtag(self,tag):
        if tag=='svg':self.svg_depth-=1

def run(root):
    pages={p.relative_to(root).as_posix():Document(p.read_text(encoding='utf-8')) for p in root.rglob('*.html') if not any(x.startswith('.') for x in p.relative_to(root).parts)}
    failures=[]; count=0
    for name,doc in pages.items():
        if doc.h1!=1:failures.append(f'{name}: {doc.h1} h1 headings')
        if doc.title!=1 or len(doc.canonical)!=1:failures.append(f'{name}: title/canonical missing or duplicated')
        if len(doc.ids)!=len(set(doc.ids)):failures.append(f'{name}: duplicate IDs')
        for im in doc.images:
            if not im.get('alt'):failures.append(f'{name}: missing descriptive alt')
            if not im.get('width') or not im.get('height'):failures.append(f'{name}: missing image dimensions')
        for ref in doc.refs:
            u=urlsplit(ref)
            if u.scheme or u.netloc:continue
            count+=1
            target=root/unquote(u.path.lstrip('/')) if u.path.startswith('/') else root/Path(name).parent/unquote(u.path)
            if not u.path:target=root/name
            if target.is_dir():target=target/'index.html'
            if not target.exists():failures.append(f'{name}: missing {ref}');continue
            if u.fragment and target.suffix=='.html':
                key=target.resolve().relative_to(root.resolve()).as_posix()
                if u.fragment not in pages[key].ids:failures.append(f'{name}: missing fragment {ref}')
    css=(root/'style.css').read_text(encoding='utf-8')
    for asset in re.findall(r"url\(['\"]?([^)'\"]+)",css):
        if not (root/asset).exists():failures.append('Missing CSS asset '+asset)
    if (root/'CNAME').read_text().strip()!='kpranathi.in':failures.append('Custom domain changed')
    result={'html_pages':len(pages),'local_references_checked':count,'failures':failures,'original_portrait_sha256':hashlib.sha256((root/'public/self_img.png').read_bytes()).hexdigest(),'original_resume_sha256':hashlib.sha256((root/'public/KPranathi_Resume.pdf').read_bytes()).hexdigest()}
    print(json.dumps(result,indent=2))
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',default='build');args=parser.parse_args()
    result=run(Path(args.root));Path('.review/static-checks.json').write_text(json.dumps(result,indent=2))
    raise SystemExit(bool(result['failures']))
