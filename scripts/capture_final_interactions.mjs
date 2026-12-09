/* Browser-rendered PNGs and sampled animation frames; no simulated dashboards. */
import {createRequire} from 'node:module';import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');const browser=await chromium.launch({channel:'chrome',headless:true});
const dir='Pranathi_Portfolio_Offline_Review/screenshots',frames='.review/animation-frames';await fs.mkdir(frames,{recursive:true});
const additions=[];const wait=page=>page.waitForTimeout(230);
for(const [device,width,height] of [['desktop',1440,1000],['mobile',390,844]]){
 for(const appearance of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height},colorScheme:appearance,hasTouch:device==='mobile',isMobile:device==='mobile'});
  await context.addInitScript(value=>localStorage.setItem('portfolio-theme',value),appearance);
  const page=await context.newPage();await page.goto('http://127.0.0.1:4173/');await page.evaluate(()=>document.fonts.ready);
  for(const [key,point] of Object.entries({bronze:[220,350],silver:[220,285],gold:[295,140]})){
   await page.locator('.lakehouse-svg').scrollIntoViewIfNeeded();
   const p=await page.locator('.lakehouse-svg').evaluate((svg,point)=>{const q=new DOMPoint(...point).matrixTransform(svg.getScreenCTM());return{x:q.x,y:q.y};},point);
   if(device==='mobile')await page.touchscreen.tap(p.x,p.y);else await page.mouse.click(p.x,p.y);
   await wait(page);
   const file=`lakehouse-${key}-${device}-${appearance}.png`;await page.locator('.hero-figure').screenshot({path:`${dir}/${file}`});
   additions.push({file,page:'lakehouse-'+key,device,appearance,width,height,kind:'interaction'});
  }
  await page.goto('http://127.0.0.1:4173/projects/fire-incidents.html');
  for(const key of (device==='desktop'?['source','batch','stream','dlt','delta','stream-delta','medallion','analytics']:['stream','dlt'])){
   await page.locator(`.architecture-figure [data-arch-node="${key}"] rect`).click();await wait(page);
   const file=`architecture-${key}-${device}-${appearance}.png`;await page.locator('.architecture-figure').screenshot({path:`${dir}/${file}`});
   additions.push({file,page:'architecture-'+key,device,appearance,width,height,kind:'interaction'});
  }
  await context.close();
 }
}
const context=await browser.newContext({viewport:{width:1280,height:1000},colorScheme:'light'});const page=await context.newPage();await page.goto('http://127.0.0.1:4173/');await page.evaluate(()=>document.fonts.ready);
let frame=0;
for(const key of ['bronze','silver','gold','bronze']){
 await page.locator(`.layer-picker [data-layer="${key}"]`).click();
 for(let i=0;i<4;i++){await page.locator('.hero-figure').screenshot({path:`${frames}/layer-${String(frame++).padStart(3,'0')}.png`});await page.waitForTimeout(120);}
}
frame=0;await page.evaluate(()=>scrollTo(0,0));
for(let state=0;state<4;state++){
 if(state)await page.locator('.appearance-toggle').click();
 for(let i=0;i<4;i++){await page.screenshot({path:`${frames}/theme-${String(frame++).padStart(3,'0')}.png`});await page.waitForTimeout(120);}
}
await browser.close();
const path='Pranathi_Portfolio_Offline_Review/screenshot-manifest.json';const current=JSON.parse(await fs.readFile(path,'utf8'));
const names=new Set(additions.map(x=>x.file));await fs.writeFile(path,JSON.stringify([...current.filter(x=>!names.has(x.file)),...additions],null,2));
console.log(`Captured ${additions.length} interaction PNGs and 32 browser animation frames.`);
