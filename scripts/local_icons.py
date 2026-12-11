"""Small local SVG icons; no font glyphs or remote icon dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ICON_ROOT=Path(__file__).resolve().parents[1]/'public/icons'
def official_paths(name):
    root=ET.parse(ICON_ROOT/(name+'.svg')).getroot()
    for element in root.iter():element.tag=element.tag.split('}')[-1]
    return ''.join(ET.tostring(child,encoding='unicode') for child in root)

UI_PATHS={name:official_paths('x' if name=='close' else name) for name in ['arrow-up-right','arrow-right','arrow-left','arrow-up','download','chevron-down','menu','close','printer','mail','code-xml','moon','sun']}

def icon(name):
    assert name in UI_PATHS
    return f'<svg class="ui-icon icon-{name}" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><use href="#ui-{name}"/></svg>'

def render_ui_icons(html):
    """Replace decorative text nodes without changing metadata, code or SVG art."""
    glyphs={'↗':'arrow-up-right','→':'arrow-right','←':'arrow-left','↑':'arrow-up','↓':'download'}
    offsets=[0]
    for line in html.splitlines(keepends=True):offsets.append(offsets[-1]+len(line))
    edits=[]
    class Scan(HTMLParser):
        skip=0
        controls=[]
        def handle_starttag(self,tag,attrs):
            if tag in ['svg','script','style','pre','code']:self.skip+=1
            if tag in ['a','button']:self.controls.append(dict(attrs))
        def handle_endtag(self,tag):
            if tag in ['svg','script','style','pre','code']:self.skip-=1
            if tag in ['a','button'] and self.controls:self.controls.pop()
        def handle_data(self,data):
            if self.skip:return
            updated=data
            attrs=self.controls[-1] if self.controls else {}
            for glyph,name in glyphs.items():
                if name=='arrow-up-right':
                    href=attrs.get('href','')
                    if attrs.get('data-icon') in UI_PATHS:name=attrs['data-icon']
                    elif 'data-print' in attrs:name='printer'
                    elif href.startswith('mailto:'):name='mail'
                    elif href and not href.startswith(('https://','http://')):name='arrow-right'
                updated=updated.replace(glyph,icon(name))
            if updated!=data:
                line,col=self.getpos();start=offsets[line-1]+col;edits.append((start,start+len(data),updated))
    Scan(convert_charrefs=False).feed(html)
    for start,end,replacement in reversed(edits):html=html[:start]+replacement+html[end:]
    symbols=''.join(f'<symbol id="ui-{name}" viewBox="0 0 24 24">{paths}</symbol>' for name,paths in UI_PATHS.items())
    sprite=f'<svg class="icon-definitions" width="0" height="0" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">{symbols}</svg>'
    return html.replace('<body>','<body>'+sprite,1)

def outline(name):
    return f'<svg class="theme-icon icon-{name}" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{UI_PATHS[name]}</svg>'

def brand(name):
    paths={'LinkedIn':'M20.45 2H3.55C2.69 2 2 2.68 2 3.52v16.96c0 .84.69 1.52 1.55 1.52h16.9c.86 0 1.55-.68 1.55-1.52V3.52c0-.84-.69-1.52-1.55-1.52ZM7.93 18.75H4.98V9.2h2.95v9.55ZM6.45 7.9a1.71 1.71 0 1 1 0-3.42 1.71 1.71 0 0 1 0 3.42Zm12.3 10.85H15.8V14.1c0-1.11-.02-2.54-1.55-2.54-1.55 0-1.79 1.21-1.79 2.46v4.73H9.5V9.2h2.83v1.31h.04c.39-.75 1.36-1.55 2.79-1.55 2.98 0 3.54 1.96 3.54 4.51v5.28Z',
    'GitHub':'M12 .8a11.2 11.2 0 0 0-3.54 21.83c.56.1.76-.24.76-.54v-2.08c-3.12.68-3.78-1.33-3.78-1.33-.51-1.3-1.25-1.65-1.25-1.65-1.02-.7.08-.69.08-.69 1.13.08 1.72 1.16 1.72 1.16 1 .72 2.03.51 2.67.39.1-.73.39-1.23.71-1.51-2.49-.28-5.11-1.25-5.11-5.54 0-1.22.44-2.22 1.15-3-.12-.28-.5-1.42.11-2.96 0 0 .94-.3 3.08 1.15A10.8 10.8 0 0 1 12 5.65c.95 0 1.9.13 2.8.38 2.14-1.45 3.08-1.15 3.08-1.15.61 1.54.23 2.68.11 2.96.72.78 1.15 1.78 1.15 3 0 4.3-2.62 5.26-5.12 5.54.4.35.76 1.03.76 2.08v3.63c0 .3.2.65.77.54A11.2 11.2 0 0 0 12 .8Z'}
    return f'<svg viewBox="0 0 24 24" width="19" height="19" fill="currentColor" aria-hidden="true" focusable="false"><path d="{paths[name]}"/></svg>'
