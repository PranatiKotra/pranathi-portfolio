"""Theme-aware inline editions of the existing portfolio illustrations."""
from pathlib import Path
from copy import deepcopy
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
ET.register_namespace('', 'http://www.w3.org/2000/svg')
NS='{http://www.w3.org/2000/svg}'

COLORS={
 '#F1EDF6':'var(--diagram-canvas, #F1EDF6)', '#FAF9F6':'var(--paper, #FAF9F6)',
 '#211D35':'var(--ink, #211D35)', '#62566F':'var(--muted, #62566F)',
 '#7660AC':'var(--accent, #7660AC)', '#67577E':'var(--muted, #67577E)',
 '#443456':'var(--ink, #443456)', '#A698BE':'var(--diagram-line, #A698BE)',
 '#C9C0D9':'var(--line, #C9C0D9)', '#ACA0C6':'var(--diagram-line, #ACA0C6)',
 '#C7BED8':'var(--diagram-line, #C7BED8)', '#F8F7F4':'var(--bg, #F8F7F4)',
 '#A295BE':'var(--diagram-line, #A295BE)', '#B6AACD':'var(--diagram-line, #B6AACD)',
 '#DBD4E8':'var(--diagram-bronze, #DBD4E8)', '#B3A3CA':'var(--diagram-side, #B3A3CA)',
 '#C9BDDC':'var(--diagram-side-light, #C9BDDC)', '#E8E3F0':'var(--diagram-silver, #E8E3F0)',
 '#D8CFE6':'var(--diagram-side-light, #D8CFE6)', '#F4F0F9':'var(--diagram-gold, #F4F0F9)',
 '#D5CAE6':'var(--diagram-side, #D5CAE6)', '#E5DDF0':'var(--diagram-side-light, #E5DDF0)',
 '#C7BDD8':'var(--diagram-line, #C7BDD8)', '#9A8AB8':'var(--diagram-line, #9A8AB8)'
}

def themed(root,prefix):
    for element in root.iter():
        if element.tag==NS+'text' and element.text:
            element.text=element.text.rstrip()+' '
        for attr in ['fill','stroke']:
            if element.get(attr) in COLORS:element.set(attr,COLORS[element.get(attr)])
        if element.get('id'):element.set('id',prefix+'-'+element.get('id'))
        if element.get('aria-labelledby'):element.set('aria-labelledby',' '.join(prefix+'-'+x for x in element.get('aria-labelledby').split()))
        if element.get('fill','').startswith('url(#'):element.set('fill',element.get('fill').replace('url(#','url(#'+prefix+'-'))
    return ET.tostring(root,encoding='unicode')

def lakehouse():
    original=ET.parse(ROOT/'public/lakehouse.svg').getroot();items=list(original)
    root=ET.Element(NS+'svg',{'viewBox':'0 0 560 470','class':'lakehouse-svg','fill':'none','role':'group','aria-label':'Lakehouse layers: Bronze ingestion, Silver transformations and Gold analytics'})
    # Preserve the exact isometric shapes and their paint order.
    paths=list(items[7]);labels=list(items[9])
    for index,key in enumerate(['bronze','silver','gold']):
        g=ET.SubElement(root,NS+'g',{'class':'layer-node','data-layer-target':key,'data-layer-svg':key,'role':'img','aria-label':key.title()+' layer','tabindex':'-1'})
        for shape in paths[index*3:index*3+3]:
            shape=deepcopy(shape);shape.set('class','layer-edge');shape.set('stroke','#B6AACD');g.append(shape)
        if key=='gold':
            g.append(deepcopy(items[8]));g.append(deepcopy(items[10]))
        label=deepcopy(labels[2-index])
        label.attrib.update({'font-family':'Arial, sans-serif','font-size':'11','font-weight':'600','letter-spacing':'2','fill':'#443456'})
        g.append(label)
    source=ET.SubElement(root,NS+'g',{'class':'lakehouse-source','data-layer-target':'bronze','data-layer-part':'source','role':'img','aria-label':'Source files: raw data ingestion','tabindex':'-1'})
    ET.SubElement(source,NS+'rect',{'class':'interactive-hit','x':'32','y':'35','width':'106','height':'115','rx':'4','fill':'transparent','stroke':'none'})
    for item in items[3:6]:source.append(deepcopy(item))
    label=deepcopy(list(items[6])[0]);label.attrib.update({'font-family':'Arial, sans-serif','font-size':'10','letter-spacing':'1.5','fill':'#67577E'});source.append(label)
    out=ET.SubElement(root,NS+'g',{'class':'lakehouse-output','data-layer-target':'gold','data-layer-part':'analytics','role':'img','aria-label':'SQL analytics: analytical datasets','tabindex':'-1'})
    ET.SubElement(out,NS+'rect',{'class':'interactive-hit','x':'433','y':'28','width':'108','height':'90','rx':'4','fill':'transparent','stroke':'none'})
    for label in list(items[6])[1:]:
        label=deepcopy(label);label.attrib.update({'font-family':'Arial, sans-serif','font-size':'10','letter-spacing':'1.5','fill':'#67577E'});out.append(label)
    out.append(deepcopy(items[11]));out.append(deepcopy(items[12]));out.append(deepcopy(items[13]))
    ET.SubElement(root,NS+'path',{'class':'layer-connection silver-connection','d':'M112 286V224','fill':'none','stroke':'var(--accent, #7660AC)','stroke-width':'2','stroke-dasharray':'4 4','aria-hidden':'true'})
    ET.SubElement(root,NS+'path',{'class':'layer-connection gold-connection','d':'M474 216V153','fill':'none','stroke':'var(--accent, #7660AC)','stroke-width':'2','stroke-dasharray':'4 4','aria-hidden':'true'})
    return themed(root,'lake')

NODES=[
 ('source','batch',32,175,184,106,'Source files',['Fire calls + incidents','DBFS landing directories']),
 ('batch','batch',306,62,257,84,'Batch SQL',['CSV views · casts · date parsing']),
 ('stream','stream',306,186,257,84,'Auto Loader',['Schemas · checkpoints']),
 ('dlt','dlt',306,310,257,84,'Declarative pipelines',['cloud_files · STREAM(LIVE…)']),
 ('delta','batch',622,62,217,84,'Delta tables',['Storage and SQL queries']),
 ('stream-delta','stream',622,186,217,84,'Streaming Delta tables',['Incremental table writes']),
 ('medallion','dlt',622,310,217,84,'Bronze / Silver / Gold',['Declarative pipeline design'])
]

def fire(prefix='fire',interactive=True):
    root=ET.Element(NS+'svg',{'viewBox':'0 0 1000 460','class':'fire-svg','role':'group' if interactive else 'img','aria-label':'Pipeline architecture: batch SQL, incremental streaming and declarative lakehouse pipelines'})
    ET.SubElement(root,NS+'rect',{'width':'1000','height':'460','fill':'#F1EDF6','rx':'4'})
    ET.SubElement(root,NS+'path',{'d':'M216 228H267V104H306M267 228H306M267 228V352H306M563 104H622M563 228H622M563 352H622M839 104H882V228H918M839 228H918M839 352H918V249','fill':'none','stroke':'#A698BE','stroke-width':'2'})
    for node,tab,x,y,w,h,title,lines in NODES:
        a={'class':'arch-node','data-arch-node':node,'data-arch-path':tab,'role':'img','aria-label':title,'tabindex':'-1'}
        if not interactive:a={k:v for k,v in a.items() if not k.startswith('data-') and k!='tabindex'}
        g=ET.SubElement(root,NS+'g',a)
        ET.SubElement(g,NS+'rect',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'rx':'4','fill':'#FAF9F6','stroke':'#C9C0D9'})
        t=ET.SubElement(g,NS+'text',{'x':str(x+20),'y':str(y+35),'font-size':'17','font-weight':'600','fill':'#211D35'});t.text=title
        for i,line in enumerate(lines):
            t=ET.SubElement(g,NS+'text',{'x':str(x+20),'y':str(y+59+i*20),'font-size':'13','fill':'#62566F'});t.text=line
    g=ET.SubElement(root,NS+'g',{'class':'arch-node','data-arch-node':'analytics','data-arch-path':'batch','role':'img','aria-label':'SQL analytics','tabindex':'-1'} if interactive else {'role':'img','aria-label':'SQL analytics'})
    ET.SubElement(g,NS+'rect',{'x':'905','y':'145','width':'61','height':'165','rx':'4','fill':'#FAF9F6','stroke':'#C9C0D9'})
    t=ET.SubElement(g,NS+'text',{'transform':'translate(942 288) rotate(-90)','font-size':'15','fill':'#211D35'});t.text='SQL ANALYTICS'
    for x,y,label in [(32,33,'PIPELINE ARCHITECTURE'),(32,435,'BATCH TRANSFORMATIONS · INCREMENTAL STREAMING · DECLARATIVE LAYERS')]:
        t=ET.SubElement(root,NS+'text',{'x':str(x),'y':str(y),'font-size':'11','letter-spacing':'1.2','fill':'#7660AC'});t.text=label
    root.set('font-family','Arial, sans-serif')
    return themed(root,prefix)

def retail():
    root=ET.parse(ROOT/'public/retail-architecture.svg').getroot()
    for element in root.iter():
        if element.text:
            element.text=element.text.replace('ARCHITECTURAL PROPOSAL · NOT IMPLEMENTED','PLANNED ARCHITECTURE').replace('Stack named in the README. Sequence and responsibilities shown here are a design proposal.','A proposed route from source data to analytical reporting.')
    root.set('class','retail-svg')
    return themed(root,'retail')
