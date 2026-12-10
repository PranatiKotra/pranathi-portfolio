"""Read-only external anchor checks; authentication/bot blocks are reported."""
from html.parser import HTMLParser
from pathlib import Path
import urllib.request, urllib.error, json
class Links(HTMLParser):
    def __init__(self):super().__init__();self.urls=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and a.get('href','').startswith('https://'):self.urls.add(a['href'])
links=Links()
for p in [Path('index.html'),Path('resume.html'),Path('notes.html'),*Path('projects').glob('*.html')]:links.feed(p.read_text(encoding='utf-8'))
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
checks=[]
for url in sorted(links.urls):
    try:
        response=opener.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'},method='HEAD'),timeout=20)
        checks.append({'url':url,'status':response.status,'final_url':response.url})
    except urllib.error.HTTPError as err:checks.append({'url':url,'status':err.code,'note':'Access restriction may require manual review' if err.code in [403,429,999] else str(err)})
    except Exception as err:checks.append({'url':url,'status':None,'note':str(err)})
Path('.review/external-links.json').write_text(json.dumps(checks,indent=2))
print(json.dumps(checks,indent=2))
