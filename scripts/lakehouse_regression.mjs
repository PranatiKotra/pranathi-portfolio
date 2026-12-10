/* Real input and rendered SVG geometry checks for the six-node lakehouse. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');
const origin=process.env.PORTFOLIO_ORIGIN||'http://127.0.0.1:4173';
const out=process.env.REVIEW_DIR||'Pranathi_Final_Refinements_Review';
await fs.mkdir(out+'/screenshots',{recursive:true});await fs.mkdir('.review/refinement-frames',{recursive:true});
const browser=await chromium.launch({channel:'chrome',headless:true});
const nodes=['source','bronze','silver','gold','analytics','delta'];
const indicators={source:'Source files',bronze:'01 / 03',silver:'02 / 03',gold:'03 / 03',analytics:'SQL analytics',delta:'Delta Lake'};
const edges={source:['source-bronze'],bronze:['source-bronze','bronze-silver'],silver:['bronze-silver','silver-gold'],gold:['silver-gold','gold-analytics'],analytics:['gold-analytics'],delta:[]};
const results={passed:[],geometry:[],transitions:[],errors:[],screenshots:[]};
const assert=(v,m)=>{if(!v)throw Error(m);};
async function input(page,key,touch=false){
 await page.locator('.lakehouse-svg').scrollIntoViewIfNeeded();
 const xy={source:[85,90],bronze:[220,350],silver:[220,285],gold:[295,140],analytics:[490,80],delta:[471,432]}[key];
 const p=await page.locator('.lakehouse-svg').evaluate((svg,xy)=>{const p=new DOMPoint(...xy).matrixTransform(svg.getScreenCTM());return {x:p.x,y:p.y};},xy);
 if(touch)await page.touchscreen.tap(p.x,p.y);else await page.mouse.click(p.x,p.y);
}
async function check(page,key,where){
 assert(await page.locator('.lakehouse-svg').getAttribute('data-node')===key,'Wrong node at '+where);
 assert(await page.locator('.lakehouse-svg [aria-pressed="true"]').count()===1,'Ambiguous selected node');
 assert(await page.locator(`[data-layer-target="${key}"]`).getAttribute('aria-pressed')==='true','Selected control mismatch');
 assert(await page.locator('.figure-header .mono').textContent()===indicators[key],'Indicator mismatch');
 assert((await page.locator('#layer-example-table').getAttribute('aria-label')).includes(key),'Sample mismatch');
 assert(await page.locator('.layer-example>p').innerText()==='Sample data','Sample label missing');
 assert((await page.locator('#layer-technologies').innerText()).length>8,'Missing technologies');
 const active=await page.locator('[data-edge][data-active="true"]').evaluateAll(es=>es.map(e=>e.dataset.edge));
 assert(JSON.stringify(active)===JSON.stringify(edges[key]),'Wrong highlighted connections');
 for(const layer of ['bronze','silver','gold'])assert(await page.locator(`.layer-picker [data-layer="${layer}"]`).getAttribute('aria-pressed')===String(layer===key),'Text navigation mismatch');
 const geometry=await page.locator('.lakehouse-svg').evaluate(svg=>{
  const anchor=name=>{const a=svg.querySelector(`[data-anchor="${name}"]`);return new DOMPoint(+a.getAttribute('cx'),+a.getAttribute('cy')).matrixTransform(a.getCTM()).matrixTransform(svg.getCTM().inverse());};
  const near=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
  const errors=[];let maximum=0;
  for(const path of svg.querySelectorAll('[data-edge]')){
   const delta=Math.max(near(path.getPointAtLength(0),anchor(path.dataset.from)),near(path.getPointAtLength(path.getTotalLength()),anchor(path.dataset.to)));maximum=Math.max(maximum,delta);
   if(delta>.9)errors.push(path.dataset.edge+': detached '+delta);
  }
  for(const path of svg.querySelectorAll('[data-storage]:not([data-storage="foundation"])')){
   const delta=near(path.getPointAtLength(0),anchor(path.dataset.storage+'-storage'));maximum=Math.max(maximum,delta);if(delta>.9)errors.push('Storage detached');
  }
  const foundation=svg.querySelector('[data-storage="foundation"]');
  const top=Math.min(...['bronze','silver','gold'].map(k=>anchor(k+'-storage').y));
  if(Math.abs(foundation.getPointAtLength(0).y-top)>.9)errors.push('Storage spine is detached');
  // Check actual rendered paths against readable labels and the SVG viewport.
  const labels=[...svg.querySelectorAll('text')].map(t=>{const b=t.getBBox(),m=t.getCTM(),inv=svg.getCTM().inverse();const a=new DOMPoint(b.x,b.y).matrixTransform(m).matrixTransform(inv),c=new DOMPoint(b.x+b.width,b.y+b.height).matrixTransform(m).matrixTransform(inv);return {l:Math.min(a.x,c.x),r:Math.max(a.x,c.x),t:Math.min(a.y,c.y),b:Math.max(a.y,c.y)};});
  for(const path of svg.querySelectorAll('[data-edge],[data-storage]'))for(let d=0;d<=path.getTotalLength();d+=3){const p=path.getPointAtLength(d);if(p.x<0||p.x>560||p.y<0||p.y>470)errors.push('Clipped path');if(labels.some(b=>p.x>b.l+1&&p.x<b.r-1&&p.y>b.t+1&&p.y<b.b-1))errors.push('Path crosses label');}
  return {maximumAnchorError:maximum,errors:[...new Set(errors)]};
 });
 assert(!geometry.errors.length,where+': '+geometry.errors.join(', '));results.geometry.push({where,key,...geometry});
}
async function shot(page,locator,name){await locator.screenshot({path:out+'/screenshots/'+name+'.png'});results.screenshots.push(name+'.png');}
async function portraitShot(page,locator,name){
 await locator.scrollIntoViewIfNeeded();const b=await locator.boundingBox(),s=await page.evaluate(()=>({x:scrollX,y:scrollY}));
 await page.screenshot({path:out+'/screenshots/'+name+'.png',clip:{x:b.x+s.x-7,y:b.y+s.y-7,width:b.width+14,height:b.height+14}});results.screenshots.push(name+'.png');
}
for(const [device,width,height] of [['desktop',1440,1000],['tablet',768,1024],['mobile',390,844]]){
 const context=await browser.newContext({viewport:{width,height},hasTouch:device!=='desktop',isMobile:device==='mobile',colorScheme:'light'});
 const page=await context.newPage();page.on('pageerror',e=>results.errors.push(e.message));
 await page.goto(origin);await page.evaluate(()=>document.fonts.ready);
 for(const appearance of ['light','dark']){
  await page.evaluate(value=>localStorage.setItem('portfolio-theme',value),appearance);await page.reload();await page.evaluate(()=>document.fonts.ready);
  for(const key of nodes){await input(page,key,device!=='desktop');await page.waitForTimeout(80);await check(page,key,device+'/'+appearance+'/moving');await page.waitForTimeout(220);await check(page,key,device+'/'+appearance+'/settled');await shot(page,page.locator('.hero-figure'),`lakehouse-${key}-${device}-${appearance}`);}
  // Every directed pair includes all specifically requested regression paths.
  for(const from of nodes)for(const to of nodes){await input(page,from,device!=='desktop');await input(page,to,device!=='desktop');await page.waitForTimeout(65);await check(page,to,device+'/'+appearance+'/'+from+'-'+to);results.transitions.push({device,appearance,from,to});}
  await input(page,'bronze',device!=='desktop');await page.waitForTimeout(270);await page.evaluate(()=>scrollTo(0,0));
  const hero=await page.locator('.hero').boundingBox();
  await page.screenshot({path:out+`/screenshots/hero-${device}-${appearance}.png`,clip:{x:0,y:0,width,height:Math.ceil(hero.y+hero.height+12)}});results.screenshots.push(`hero-${device}-${appearance}.png`);
  if(device==='desktop'){
   await portraitShot(page,page.locator('.hero-identity img'),'portrait-hero-'+appearance);await portraitShot(page,page.locator('.about-portrait>img'),'portrait-about-'+appearance);
   await shot(page,page.locator('.appearance-toggle'),'theme-toggle-'+appearance);await shot(page,page.locator('.hero-social-links'),'social-links-'+appearance);
  }
 }
 await input(page,'gold',device!=='desktop');
 const storage=await page.locator('.lakehouse-svg').evaluate(svg=>{const p=new DOMPoint(538,350).matrixTransform(svg.getScreenCTM());return {x:p.x,y:p.y};});
 if(device==='desktop')await page.mouse.click(storage.x,storage.y);else await page.touchscreen.tap(storage.x,storage.y);
 await page.waitForTimeout(270);await check(page,'delta',device+'/storage-connector-hit');
 for(const key of nodes){await input(page,key,device!=='desktop');for(let i=0;i<2;i++){await page.locator('.appearance-toggle').click();await page.waitForTimeout(70);await check(page,key,device+'/theme-switch/'+i);}}
 // Keyboard navigation includes all six controls, without creating six large buttons.
 await page.locator('[data-layer-target="source"]').focus();await page.keyboard.press('Enter');
 for(const key of nodes){await page.locator(`[data-layer-target="${key}"]`).focus();await page.keyboard.press('Space');await page.waitForTimeout(270);await check(page,key,device+'/keyboard');assert(await page.locator(`[data-layer-target="${key}"]`).evaluate(el=>el.matches(':focus-visible')),'Missing keyboard focus');}
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Page overflow');
 results.passed.push(device+': six nodes, all directed transitions, pointer/touch, keyboard, theme switching and rendered connector geometry');
 if(device==='desktop'){
  let frame=0;for(const key of nodes){await input(page,key);await page.waitForTimeout(270);for(let i=0;i<2;i++)await page.locator('.hero-figure').screenshot({path:'.review/refinement-frames/layer-'+String(frame++).padStart(2,'0')+'.png'});}
  frame=0;for(let i=0;i<6;i++){await page.locator('.appearance-toggle').click();await page.waitForTimeout(80);await page.evaluate(()=>scrollTo(0,0));await page.screenshot({path:'.review/refinement-frames/theme-'+String(frame++).padStart(2,'0')+'.png'});}
 }
 await context.close();
}
const noJS=await browser.newContext({javaScriptEnabled:false,colorScheme:'dark'});const np=await noJS.newPage();await np.goto(origin);assert(await np.locator('#layer-description').isVisible(),'No-JS fallback missing');assert(await np.locator('[data-edge]').count()===4,'No-JS flow missing');await noJS.close();
assert(!results.errors.length,'Console errors');await fs.writeFile(out+'/Interaction_Results.json',JSON.stringify(results,null,2));
console.log(JSON.stringify({screenshots:results.screenshots.length,transitions:results.transitions.length,geometryChecks:results.geometry.length,passed:results.passed,errors:results.errors},null,2));await browser.close();
