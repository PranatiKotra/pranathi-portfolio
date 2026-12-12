/* Review-only: screenshot geometry, image links and mobile access to full-size captures. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
import path from 'node:path';
process.env.PLAYWRIGHT_BROWSERS_PATH=path.resolve('.review/browser-engines');
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium,webkit}=require('playwright-core');
const origin=process.env.PORTFOLIO_ORIGIN||'http://127.0.0.1:4173';
const out='.review/notebook-captures';await fs.mkdir(out,{recursive:true});
const results={contexts:[],screenshots:[],errors:[]};
const assert=(value,message)=>{if(!value)throw Error(message);};
for(const engine of ['chromium','webkit']){
 const browser=await (engine==='chromium'?chromium.launch({channel:'chrome',headless:true}):webkit.launch({headless:true}));
 for(const width of [320,390,768,1440])for(const theme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height:1000},colorScheme:theme});
  const page=await context.newPage();page.on('pageerror',error=>results.errors.push(error.message));
  await page.goto(origin+'/projects/fire-incidents.html');await page.evaluate(()=>document.fonts.ready);
  const images=page.locator('.capture-card img');assert(await images.count()===3,'Expected three captures');
  for(const image of await images.all()){
   await image.scrollIntoViewIfNeeded();await image.evaluate(img=>img.decode());
   const state=await image.evaluate(img=>({loaded:img.complete&&img.naturalWidth>0,ratio:img.clientWidth/img.clientHeight,natural:img.naturalWidth/img.naturalHeight,filter:getComputedStyle(img).filter}));
   assert(state.loaded&&Math.abs(state.ratio-state.natural)<0.025,'Screenshot is missing or distorted');
   assert(state.filter==='none','Evidence pixels should not be recolored');
  }
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Page overflow');
  const cards=await page.locator('.capture-card').evaluateAll(nodes=>nodes.map(node=>({x:node.getBoundingClientRect().x,y:node.getBoundingClientRect().y,width:node.getBoundingClientRect().width})));
  if(width<=700)assert(cards[0].y<cards[1].y&&cards[1].y<cards[2].y,'Mobile cards must stack');
  else assert(Math.abs(cards[1].y-cards[2].y)<1&&cards[0].width>cards[1].width,'Desktop detail cards must share a row');
  for(const link of await page.locator('.capture-card figcaption a').all()){
   assert((await link.boundingBox()).height>=44,'Full-size link too small');
   assert((await page.request.get(new URL(await link.getAttribute('href'),page.url()).href)).ok(),'Full-size asset failed');
  }
  await page.locator('.capture-feature .text-link').scrollIntoViewIfNeeded();
  const popupPromise=context.waitForEvent('page');await page.locator('.capture-feature .text-link').click();
  const popup=await popupPromise;await popup.waitForLoadState();assert(popup.url().endsWith('/dlt-completed.png'),'Full-size link did not open the image');await popup.close();
  if(width===390||width===1440){
   await page.locator('#notebook-captures').scrollIntoViewIfNeeded();
   for(const [label,selector] of [['run','.capture-feature'],['sql','.capture-card:nth-child(2)']]){
    await page.locator(selector).scrollIntoViewIfNeeded();
    const filename=`${engine}-${width}-${theme}-${label}.png`;await page.screenshot({path:out+'/'+filename});results.screenshots.push(filename);
   }
  }
  results.contexts.push({engine,width,theme,captures:3,aspectRatios:true,fullSizeLinks:true,noOverflow:true});
  await context.close();
 }
 // Screenshots remain usable without JavaScript.
 const context=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:900}});
 const page=await context.newPage();await page.goto(origin+'/projects/fire-incidents.html');
 assert(await page.locator('.capture-card').count()===3,'No-JS captures missing');await context.close();
 await browser.close();
}
await fs.writeFile(out+'/results.json',JSON.stringify(results,null,2));
console.log(JSON.stringify({contexts:results.contexts.length,screenshots:results.screenshots.length,errors:results.errors}));
assert(results.errors.length===0,'Browser errors');
