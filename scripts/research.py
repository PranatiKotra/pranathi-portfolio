"""Refresh public source snapshots for the redesign audit (never published)."""
import json, urllib.request, pathlib, re

out = pathlib.Path('.review/sources')
out.mkdir(parents=True, exist_ok=True)
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Portfolio-Source-Review'})
    return opener.open(req, timeout=35).read()

for repo in ['pranathi-portfolio','databricks-fire-incidents-pipeline','RetailIQ-Azure-Databricks-Retail-Analytics-Platform','OasisInfobyte']:
    try:
        info = json.loads(get(f'https://api.github.com/repos/PranatiKotra/{repo}'))
        branch = info['default_branch']
        tree = json.loads(get(f'https://api.github.com/repos/PranatiKotra/{repo}/git/trees/{branch}?recursive=1'))
        (out/f'{repo}-tree.json').write_text(json.dumps(tree,indent=2), encoding='utf-8')
        files = [e['path'] for e in tree['tree'] if e['type']=='blob']
        print(repo, branch, files)
        for name in files:
            if repo == 'pranathi-portfolio' or name.endswith(('.py','.sql','.md')):
                data = get(f'https://raw.githubusercontent.com/PranatiKotra/{repo}/{branch}/{urllib.parse.quote(name)}')
                path = out/repo/name
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(data)
    except Exception as e:
        print(repo, type(e).__name__, str(e))

for host in ['kpranathi.in','vaditya.in']:
    try:
        (out/f'{host}.html').write_bytes(get(f'https://{host}/'))
    except Exception as e: print(host, str(e))

try:
    css = get('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap').decode()
    urls = re.findall(r'url\((https://[^)]+)\)',css)
    font = pathlib.Path('public/fonts'); font.mkdir(exist_ok=True)
    for i,url in enumerate(dict.fromkeys(urls)):
        (font/f'manrope-{i}.ttf').write_bytes(get(url))
    (out/'font.css').write_text(css)
    (font/'OFL.txt').write_bytes(get('https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/OFL.txt'))
    print('Fonts downloaded', len(set(urls)))
except Exception as e: print('Font',str(e))
