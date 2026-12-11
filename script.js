/* All content is static HTML; JavaScript enhances controls only. */
document.documentElement.classList.add('js');
function createUiIcon(name) {
  const ns = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(ns, 'svg');
  Object.entries({class:'ui-icon icon-'+name,viewBox:'0 0 24 24',width:'16',height:'16',fill:'none',stroke:'currentColor','stroke-width':'1.65','stroke-linecap':'round','stroke-linejoin':'round','aria-hidden':'true',focusable:'false'}).forEach(([key,value]) => svg.setAttribute(key,value));
  const use = document.createElementNS(ns, 'use');
  use.setAttribute('href', '#ui-'+name); svg.append(use); return svg;
}
const menuToggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.site-nav');
// WebKit's default keyboard mode can skip links unless their tab stop is explicit.
nav?.querySelectorAll('a').forEach(link => { link.tabIndex = 0; });
function setMenu(open) {
  nav?.classList.toggle('open', open);
  menuToggle?.setAttribute('aria-expanded', String(open));
  menuToggle?.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  const label = menuToggle?.querySelector('[data-menu-label]');
  if (label) label.textContent = open ? 'Close' : 'Menu';
}
function closeMenu() { setMenu(false); }
menuToggle?.addEventListener('click', () => {
  setMenu(menuToggle.getAttribute('aria-expanded') !== 'true');
});
nav?.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.addEventListener('pointerdown', event => {
  if (nav?.classList.contains('open') && !event.target.closest('.site-header')) closeMenu();
});
document.addEventListener('focusin', event => {
  if (nav?.classList.contains('open') && !event.target.closest('.site-header')) closeMenu();
});
matchMedia('(max-width: 700px)').addEventListener('change', closeMenu);
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav?.classList.contains('open')) { closeMenu(); menuToggle?.focus(); }
});
const themeButtons = [...document.querySelectorAll('[data-theme-toggle]')];
let manualAppearance = false;
let appearanceUpdate = 0;
try { manualAppearance = ['light', 'dark'].includes(localStorage.getItem('portfolio-theme')); } catch { /* Optional storage. */ }
function setTheme(dark) {
  const update = ++appearanceUpdate;
  document.documentElement.classList.add('theme-changing');
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.body.classList.toggle('dark-mode', dark);
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.content = dark ? '#211D2D' : '#F8F7F4';
  themeButtons.forEach(button => {
    button.setAttribute('aria-pressed', String(dark));
    if (button.classList.contains('appearance-toggle')) {
      const label = dark ? 'Switch to light appearance' : 'Switch to dark appearance';
      button.setAttribute('aria-label', label); button.title = label;
    } else {
      const label = button.querySelector('[data-theme-label]');
      if (label) label.textContent = dark ? 'Light appearance' : 'Dark appearance';
    }
  });
  // Apply all surfaces and foregrounds together; retain normal control transitions.
  void document.documentElement.offsetWidth;
  requestAnimationFrame(() => requestAnimationFrame(() => {
    if (update === appearanceUpdate) document.documentElement.classList.remove('theme-changing');
  }));
}
setTheme(document.documentElement.dataset.theme === 'dark');
themeButtons.forEach(button => button.addEventListener('click', () => {
  const dark = document.documentElement.dataset.theme !== 'dark';
  manualAppearance = true; setTheme(dark);
  try { localStorage.setItem('portfolio-theme', dark ? 'dark' : 'light'); } catch { /* Optional storage. */ }
}));
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', event => {
  if (!manualAppearance) setTheme(event.matches);
});

const layers = {
  source:{title:'Source files.',description:'CSV, JSON and other incoming records enter the lakehouse before refinement. These sample records illustrate the concept, rather than a project run.',technologies:'CSV / JSON / source records',columns:['CallDate','City','Delay'],row:['"01/01/2026"','"Sample"','"5.2"']},
  bronze:{title:'Start with the source.',description:'Ingest raw records and ingestion metadata into Delta tables, keeping the original fields available for Silver transformations.',technologies:'Auto Loader · PySpark · Delta Lake',columns:['CallDate','City','Delay'],row:['"01/01/2026"','"Sample"','"5.2"']},
  silver:{title:'Give the data structure.',description:'Validate schemas, convert types, cleanse and deduplicate records before transforming them for Gold. These are general lakehouse concepts.',technologies:'PySpark · Spark SQL · Delta Lake',columns:['CallDate','City','Delay'],row:['2026-01-01','Sample','5.2']},
  gold:{title:'Make the data useful.',description:'Aggregate refined records into dimensional models and business-ready datasets for SQL queries and BI reporting.',technologies:'Spark SQL · SQL · BI reporting',columns:['City','Calls','AvgDelay'],row:['Sample','1','5.2']},
  analytics:{title:'Query the analytical tables.',description:'Use SQL to query Gold datasets and support downstream reports. The query below is an illustrative example.',technologies:'SQL · analytical queries · BI reporting',columns:['Sample SQL query'],row:['SELECT City, COUNT(*) AS Calls FROM gold_calls GROUP BY City;']},
  delta:{title:'Delta Lake supports every layer.',description:'Bronze, Silver and Gold are Delta tables. Delta Lake provides ACID transactions, schema enforcement and table history as their shared storage foundation.',technologies:'Delta Lake · ACID transactions · schema enforcement',columns:['Layer','Storage'],row:['Bronze / Silver / Gold','Delta tables']}
};
const svgLayerButtons=[...document.querySelectorAll('[data-layer-target]')];
const layerControls=[...document.querySelectorAll('.layer-picker [data-layer]')];
const lakeSvg=document.querySelector('.lakehouse-svg');
let geometryFrame;
function lakeAnchor(name){
  const anchor=lakeSvg.querySelector(`[data-anchor="${name}"]`);
  return new DOMPoint(+anchor.getAttribute('cx'),+anchor.getAttribute('cy')).matrixTransform(anchor.getCTM()).matrixTransform(lakeSvg.getCTM().inverse());
}
function updateLakehouseGeometry(){
  if(!lakeSvg)return;
  lakeSvg.querySelectorAll('[data-edge]').forEach(edge=>{
    const a=lakeAnchor(edge.dataset.from),b=lakeAnchor(edge.dataset.to),x=+edge.dataset.via;
    edge.setAttribute('d',`M${a.x} ${a.y}H${x}V${b.y}H${b.x}`);
  });
  lakeSvg.querySelectorAll('[data-storage]').forEach(edge=>{
    if(edge.dataset.storage==='foundation')return;
    const a=lakeAnchor(edge.dataset.storage+'-storage');edge.setAttribute('d',`M${a.x} ${a.y}H538`);
  });
  const top=Math.min(...['bronze','silver','gold'].map(key=>lakeAnchor(key+'-storage').y));
  const foundation=`M538 ${top}V416H400V430H412`;
  lakeSvg.querySelector('[data-storage="foundation"]').setAttribute('d',foundation);
  lakeSvg.querySelector('.storage-hit').setAttribute('d',foundation);
}
function followLakehouseMotion(){
  cancelAnimationFrame(geometryFrame);
  const end=performance.now()+260;
  function frame(){updateLakehouseGeometry();if(performance.now()<end)geometryFrame=requestAnimationFrame(frame);}
  frame();
}
function selectLayer(key){
  const data=layers[key];if(!data)return;
  layerControls.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.layer===key)));
  svgLayerButtons.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.layerTarget===key)));
  if(lakeSvg){
    lakeSvg.dataset.layer=key;lakeSvg.dataset.node=key;
    const active={source:['source-bronze'],bronze:['source-bronze','bronze-silver'],silver:['bronze-silver','silver-gold'],gold:['silver-gold','gold-analytics'],analytics:['gold-analytics'],delta:[]}[key];
    lakeSvg.querySelectorAll('[data-edge]').forEach(edge=>edge.dataset.active=String(active.includes(edge.dataset.edge)));
    lakeSvg.querySelectorAll('[data-storage]').forEach(edge=>edge.dataset.active=String(key==='delta'));
    followLakehouseMotion();
  }
  const description=document.getElementById('layer-description');
  if(description){
    const strong=document.createElement('strong');strong.textContent=data.title;
    description.replaceChildren(strong,document.createTextNode(' '+data.description));
    document.getElementById('layer-technologies').textContent=data.technologies;
    const table=document.getElementById('layer-example-table');table.setAttribute('aria-label','Sample '+key+' data');
    const header=document.createElement('tr'),row=document.createElement('tr');
    data.columns.forEach(value=>{const cell=document.createElement('th');cell.scope='col';cell.textContent=value;header.append(cell);});
    data.row.forEach(value=>{const cell=document.createElement('td');cell.textContent=value;row.append(cell);});
    table.tHead.replaceChildren(header);table.tBodies[0].replaceChildren(row);
  }
  const count=document.querySelector('.figure-header .mono');
  if(count)count.textContent=['bronze','silver','gold'].includes(key)?`0${['bronze','silver','gold'].indexOf(key)+1} / 03`:{source:'Source files',analytics:'SQL analytics',delta:'Delta Lake'}[key];
}
layerControls.forEach(button=>button.addEventListener('click',()=>selectLayer(button.dataset.layer)));
svgLayerButtons.forEach(button=>{
  button.setAttribute('role','button');button.setAttribute('tabindex','0');button.setAttribute('aria-pressed','false');
  button.addEventListener('click',()=>selectLayer(button.dataset.layerTarget));
  button.addEventListener('keydown',event=>{
    if(['Enter',' '].includes(event.key)){event.preventDefault();selectLayer(button.dataset.layerTarget);}
    const order=['source','bronze','silver','gold','analytics','delta'];
    const offset=['ArrowRight','ArrowDown'].includes(event.key)?1:['ArrowLeft','ArrowUp'].includes(event.key)?-1:0;
    if(offset){event.preventDefault();const next=order[(order.indexOf(button.dataset.layerTarget)+offset+6)%6];selectLayer(next);lakeSvg.querySelector(`[data-layer-target="${next}"]`).focus();}
  });
});
if(layerControls.length){selectLayer('bronze');window.addEventListener('resize',followLakehouseMotion);matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',followLakehouseMotion);}

const architecture = {
  source: {path:'batch',title:'Source files',description:'Fire-call and incident CSV files are staged in separate DBFS landing directories. Each dataset follows its own schema.',file:'delta_tables.sql'},
  batch: {path:'batch',title:'Batch SQL',description:'CSV views, date parsing and type conversions lead into Delta table creation.',file:'delta_tables.sql'},
  stream: {path:'stream',title:'Auto Loader',description:'PySpark reads incoming CSV files with explicit schemas and a schema location. Separate write checkpoints track query progress.',file:'streaming_pipeline.py'},
  dlt: {path:'dlt',title:'Declarative pipelines',description:'SQL definitions connect Bronze ingestion, Silver column selection and Gold analytical aggregates.',file:'dlt_pipeline.sql'},
  delta: {path:'batch',title:'Delta tables',description:'USING DELTA materializes transformed data in storage, ready for SQL queries by call type, city and date.',file:'delta_tables.sql'},
  'stream-delta': {path:'stream',title:'Streaming Delta tables',description:'Incremental writes append incoming data to named Delta tables. Each streaming query has its own checkpoint directory.',file:'streaming_pipeline.py'},
  medallion: {path:'dlt',title:'Bronze / Silver / Gold',description:'The declarative design moves from raw CSV ingestion to selected fields and grouped call-count, delay and injury tables.',file:'dlt_pipeline.sql'},
  analytics: {path:'batch',title:'SQL analytics',description:'Queries group calls by type and city, calculate average delay and examine monthly and neighborhood patterns.',file:'delta_tables.sql'}
};
const architectureNodes = [...document.querySelectorAll('.architecture-figure [data-arch-node]')];
function renderArchitecture(key) {
  const data = architecture[key]; if (!data || !architectureNodes.length) return;
  architectureNodes.forEach(node => node.setAttribute('aria-pressed', String(node.dataset.archNode === key)));
  document.querySelector('.architecture-figure .fire-svg').dataset.activePath = data.path;
  document.getElementById('architecture-title').textContent = data.title;
  document.getElementById('architecture-description').textContent = data.description;
  const link = document.getElementById('architecture-source');
  link.href = 'https://github.com/PranatiKotra/databricks-fire-incidents-pipeline/blob/main/src/' + data.file;
  link.replaceChildren(document.createTextNode('Explore ' + data.file + ' '), createUiIcon('arrow-up-right'));
}
const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
function selectTab(tab, nodeKey = tab.id.replace("tab-", "")) {
  tabs.forEach(other => {
    const selected = other === tab;
    other.setAttribute('aria-selected', String(selected)); other.tabIndex = selected ? 0 : -1;
    const panel = document.getElementById(other.getAttribute('aria-controls'));
    if (panel) panel.hidden = !selected;
  });
  renderArchitecture(nodeKey);
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectTab(tab));
  tab.addEventListener('keydown', event => {
    let next;
    if (event.key === 'ArrowRight') next = tabs[(index + 1) % tabs.length];
    if (event.key === 'ArrowLeft') next = tabs[(index + tabs.length - 1) % tabs.length];
    if (event.key === 'Home') next = tabs[0];
    if (event.key === 'End') next = tabs[tabs.length - 1];
    if (next) { event.preventDefault(); selectTab(next); next.focus(); }
  });
});
if (tabs.length) selectTab(tabs[0]);
architectureNodes.forEach(node => {
  node.setAttribute('role','button'); node.setAttribute('tabindex','0');
  node.setAttribute('aria-label',[...node.querySelectorAll('text')].map(text=>text.textContent).join(' '));
  const activate = () => selectTab(document.getElementById('tab-'+architecture[node.dataset.archNode].path), node.dataset.archNode);
  node.addEventListener('click',activate);
  node.addEventListener('keydown',event=>{ if(['Enter',' '].includes(event.key)){event.preventDefault();activate();} });
});
const contactForm = document.getElementById('contactForm');
function validateContactField(field) {
  const error = document.getElementById(field.id+'-error');
  let message = '';
  if (!field.value.trim()) message = field.id === 'senderEmail' ? 'Enter your email address.' : 'Enter a message.';
  else if (!field.validity.valid) message = field.id === 'senderEmail' ? 'Enter a valid email address, such as you@company.com.' : 'Keep your message within 4,000 characters.';
  error.textContent = message; error.hidden = !message;
  if (message) field.setAttribute('aria-invalid','true'); else field.removeAttribute('aria-invalid');
  return !message;
}
if (contactForm) {
  contactForm.noValidate = true;
  contactForm.querySelector('[type="submit"]').disabled = false;
  for (const id of ['senderEmail','contactMessage']) {
    const field = document.getElementById(id);
    field.addEventListener('input', () => { if (field.hasAttribute('aria-invalid')) validateContactField(field); });
  }
}
contactForm?.addEventListener('submit', event => {
  event.preventDefault();
  const fields = ['senderEmail','contactMessage'].map(id => document.getElementById(id));
  const invalid = fields.filter(field => !validateContactField(field));
  const status = document.getElementById('form-status');
  if (invalid.length) { status.textContent = ''; invalid[0].focus(); return; }
  const email = document.getElementById('senderEmail').value.trim();
  const type = document.getElementById('contactType').value;
  const message = document.getElementById('contactMessage').value.trim();
  const body = `Hello Pranathi,\n\nType: ${type}\nMy email: ${email}\n\n${message}\n`;
  window.location.href = `mailto:pranatikotra@gmail.com?subject=${encodeURIComponent(type + ' inquiry from portfolio')}&body=${encodeURIComponent(body)}`;
  status.textContent = 'Your email app has been requested. If no draft opens, email pranatikotra@gmail.com directly.';
});
document.querySelector('[data-print]')?.addEventListener('click', () => window.print());
