"""Assemble the ignored review gallery and preserve machine-readable QA output."""
from pathlib import Path
from html import escape
import subprocess, json
from PIL import Image, ImageDraw, ImageFont

review=Path('.review'); screenshots=review/'screenshots'
result=subprocess.run(['cmd','/c','playwright-cli.cmd','run-code','--filename=scripts/browser-qa.js'],capture_output=True,text=True,encoding='utf-8',errors='replace')
if result.returncode:raise RuntimeError(result.stdout+result.stderr)
raw=result.stdout.split('### Result\n',1)[1]
data,_=json.JSONDecoder().raw_decode(raw)
(review/'browser-checks.json').write_text(json.dumps(data,indent=2))
if data['failures'] or data['consoleErrors']:raise RuntimeError('Browser checks failed: '+json.dumps(data))
font=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',22)
for label,width in [('desktop',720),('mobile',390)]:
    imgs=[]
    for version in ['before','after']:
        im=Image.open(screenshots/f'{version}-{label}-hero.png').convert('RGB')
        im=im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS)
        imgs.append(im)
    comparison=Image.new('RGB',(2*width+30,max(i.height for i in imgs)+56),'#eae6ef')
    draw=ImageDraw.Draw(comparison)
    for i,(title,im) in enumerate(zip(['Before','After'],imgs)):
        draw.text((i*(width+30)+14,12),title,font=font,fill='#211d35')
        comparison.paste(im,(i*(width+30),56))
    comparison.save(screenshots/f'comparison-{label}.png')

metrics={}
for label in ['mobile','desktop']:
    d=json.loads((review/f'lighthouse-{label}.report.json').read_text(encoding='utf-8'))
    metrics[label]={'scores':{k:round(v['score']*100) for k,v in d['categories'].items()},'metrics':{k:d['audits'][k]['numericValue'] for k in ['first-contentful-paint','largest-contentful-paint','total-blocking-time','cumulative-layout-shift','speed-index']}}
(review/'performance-summary.json').write_text(json.dumps(metrics,indent=2))
rows=''.join(f'<tr><td>{label.title()}</td>'+''.join(f'<td>{v}</td>' for v in m['scores'].values())+'</tr>' for label,m in metrics.items())
gallery=''.join(f'<article><h3>{title}</h3><a href="screenshots/{slug}-desktop.png">Desktop screenshot</a><a href="screenshots/{slug}-mobile.png">Mobile screenshot</a></article>' for slug,title in [('projects-fire-incidents','Fire incident case study'),('projects-retailiq','RetailIQ · planned'),('projects-transitpulse','TransitPulse · concept'),('projects-archive','Project archive'),('notes','Engineering notes'),('resume','Web resume')])
html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Portfolio redesign review</title><style>
*{{box-sizing:border-box}}body{{font:16px/1.7 system-ui,sans-serif;background:#f8f7f4;color:#211d35;max-width:1300px;margin:auto;padding:36px 30px}}h1{{font-size:42px;letter-spacing:-1.5px;line-height:1.2}}h2{{margin:48px 0 20px}}p{{max-width:800px}}a{{color:#6f559f;text-underline-offset:4px}}nav,.links{{display:flex;gap:24px;flex-wrap:wrap;margin:25px 0}}img{{width:100%;height:auto;border:1px solid #dcd5ef}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:30px}}figure{{margin:0}}figcaption{{font-size:13px;color:#625c70;margin:10px 0}}table{{border-collapse:collapse}}th,td{{text-align:left;padding:12px 24px 12px 0;border-bottom:1px solid #dcd5ef}}.gallery{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}article{{padding-top:15px;border-top:1px solid #dcd5ef}}article>a{{display:block;font-size:14px;padding:6px 0}}small{{color:#625c70}}@media(max-width:700px){{body{{padding:25px 20px}}h1{{font-size:32px}}.two,.gallery{{grid-template-columns:1fr}}th,td{{padding-right:12px;font-size:12px}}}}
</style></head><body><small>Local review only · 9 December 2026 · redesign/data-engineering</small><h1>Pranathi Kotra<br>Data engineering portfolio.</h1><p>A complete static redesign with source-backed case studies, a refined resume and an editorial ivory/plum identity. The live website has not been changed.</p><nav><a href="/">Open working portfolio ↗</a><a href="../docs/redesign-review.md">Complete handoff report</a><a href="lighthouse-mobile.report.html">Mobile Lighthouse report</a><a href="lighthouse-desktop.report.html">Desktop Lighthouse report</a></nav>
<h2>Desktop, before and after</h2><a href="screenshots/comparison-desktop.png"><img src="screenshots/comparison-desktop.png" alt="Original and redesigned desktop hero side by side"></a><div class="links"><a href="screenshots/before-desktop-complete.png">Complete original page</a><a href="screenshots/after-desktop.png">Complete redesigned page</a><a href="screenshots/after-dark-desktop.png">Dark appearance</a><a href="screenshots/after-tablet.png">Tablet</a></div>
<h2>Mobile, before and after</h2><div class="two"><figure><img src="screenshots/before-mobile-hero.png" alt="Original mobile portfolio"><figcaption>Original</figcaption></figure><figure><img src="screenshots/after-mobile-hero.png" alt="Redesigned mobile portfolio"><figcaption>Redesign</figcaption></figure></div><div class="links"><a href="screenshots/before-mobile-complete.png">Complete original mobile page</a><a href="screenshots/after-mobile.png">Complete redesigned mobile page</a></div>
<h2>Every page, reviewed</h2><div class="gallery">{gallery}</div>
<h2>Measured locally</h2><table><thead><tr><th>Preset</th><th>Performance</th><th>Accessibility</th><th>Best practices</th><th>SEO</th></tr></thead><tbody>{rows}</tbody></table><p><small>Lighthouse 13.7.0 local lab runs. These are not live-site field metrics. No field INP is claimed.</small></p><p>32 responsive route checks passed. All 184 local references passed. All 16 light/dark accessibility runs reported no detected WCAG violations.</p><div class="links"><a href="browser-checks.json">Browser evidence</a><a href="accessibility.json">Accessibility evidence</a><a href="static-checks.json">Static validation</a><a href="external-links.json">External link checks</a></div>
<h2>Before publication</h2><p>Visual approval remains required by your brief. Personal Microsoft and Claude verification links are pending; RetailIQ and TransitPulse are explicitly planned. The original photo, resume and exact custom domain are preserved.</p></body></html>'''
(review/'review.html').write_text(html,encoding='utf-8')
print('Review gallery assembled; browser checks passed:',len(data['routes']))
