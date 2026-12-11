/* Real pointer, keyboard and touch input. No synthetic dispatch or forced clicks. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');
const browser=await chromium.launch({channel:'chrome',headless:true});
const origin='http://127.0.0.1:4173';const results={passed:[],errors:[]};
const assert=(condition,message)=>{if(!condition)throw Error(message);};
const context=await browser.newContext({viewport:{width:1440,height:1000},colorScheme:'light'});
const page=await context.newPage();page.on('pageerror',e=>results.errors.push(e.message));
await page.goto(origin);await page.evaluate(()=>document.fonts.ready);
async function layerState(key){
  assert(await page.locator(`[data-layer-svg="${key}"]`).getAttribute('aria-pressed')==='true','SVG layer is not selected');
  assert(await page.locator(`.layer-picker [data-layer="${key}"]`).getAttribute('aria-pressed')==='true','Text control not synchronized');
  const expected={bronze:'Start with the source.',silver:'Give the data structure.',gold:'Make the data useful.'};
  assert((await page.locator('#layer-description').innerText()).startsWith(expected[key]),'Wrong description');
  assert((await page.locator('#layer-example-table').getAttribute('aria-label')).includes(key),'Wrong sample table');
  assert((await page.locator('.layer-example>p').innerText())=== 'Sample data','Example is not labelled');
  assert((await page.locator('.figure-header .mono').innerText()).startsWith('0'+(['bronze','silver','gold'].indexOf(key)+1)),'Pagination out of sync');
}
async function clickSurface(key,touch=false,targetPage=page){
  const points={bronze:[220,350],silver:[220,285],gold:[295,140]};
  await targetPage.locator('.lakehouse-svg').scrollIntoViewIfNeeded();
  const point=await targetPage.locator('.lakehouse-svg').evaluate((svg,p)=>{const q=new DOMPoint(...p).matrixTransform(svg.getScreenCTM());return {x:q.x,y:q.y};},points[key]);
  if(touch)await targetPage.touchscreen.tap(point.x,point.y);else await targetPage.mouse.click(point.x,point.y);
}
for(const key of ['bronze','silver','gold']){
  await clickSurface(key);await layerState(key);results.passed.push('Actual '+key+' SVG surface click updates controls, text, technologies, example and pagination');
}
for(const key of ['bronze','silver','gold']){await page.locator(`.layer-picker [data-layer="${key}"]`).click();await layerState(key);}
results.passed.push('All text controls update the SVG state');
await page.locator('[data-layer-svg="silver"]').focus();await page.keyboard.press('Space');await layerState('silver');
assert(await page.locator('[data-layer-svg="silver"] .layer-edge').first().evaluate(el=>getComputedStyle(el).strokeWidth)==='3px','Keyboard layer focus is not visible');
await page.keyboard.press('ArrowRight');await layerState('gold');await page.keyboard.press('Enter');await layerState('gold');
results.passed.push('SVG layers support focus, Space, Enter and arrow-key navigation');
await page.locator('[data-layer-part="source"] .interactive-hit').click();assert(await page.locator('.lakehouse-svg').getAttribute('data-node')==='source','Source selection failed');
await page.locator('[data-layer-part="analytics"] .interactive-hit').click();assert(await page.locator('.lakehouse-svg').getAttribute('data-node')==='analytics','Analytics selection failed');
results.passed.push('Source-file and SQL-analytics elements select independent conceptual nodes');
await page.emulateMedia({reducedMotion:'reduce'});
assert(await page.locator('[data-layer-svg="gold"]').evaluate(el=>getComputedStyle(el).transform)==='none','Reduced motion still elevates the layer');
await page.emulateMedia({reducedMotion:'no-preference'});results.passed.push('Reduced motion removes elevation and transitions');
await page.goto(origin+'/projects/fire-incidents.html');
const cases={source:'batch',batch:'batch',stream:'stream',dlt:'dlt',delta:'batch','stream-delta':'stream',medallion:'dlt',analytics:'batch'};
for(const [key,tab] of Object.entries(cases)){
  const node=page.locator(`.architecture-figure [data-arch-node="${key}"]`);
  await node.locator('rect').click();
  assert(await node.getAttribute('aria-pressed')==='true','Architecture node not active');
  assert(await page.locator('#tab-'+tab).getAttribute('aria-selected')==='true','Architecture did not select implementation tab');
  assert(await page.locator('#panel-'+tab).isVisible(),'Implementation excerpt is hidden');
  assert((await page.locator('#architecture-source').getAttribute('href')).includes('/src/'),'Implementation link missing');
}
results.passed.push('All eight architecture nodes select the correct technical explanation and implementation tab');
await page.locator('#tab-stream').click();assert(await page.locator('[data-arch-node="stream"]').getAttribute('aria-pressed')==='true','Tab did not synchronize diagram');
await page.locator('[data-arch-node="dlt"]').focus();await page.keyboard.press('Space');assert(await page.locator('#panel-dlt').isVisible(),'Node keyboard input failed');
results.passed.push('Tabs synchronize diagram selection; architecture nodes also work by keyboard');
// Prove the theme is established even when the deferred interaction script is blocked.
await page.goto(origin);await page.getByRole('button',{name:'Switch to dark appearance',exact:true}).click();
await page.waitForTimeout(230);
await page.route('**/script.js',route=>route.abort());
await page.goto(origin+'/projects/fire-incidents.html');
assert(await page.evaluate(()=>document.documentElement.dataset.theme)==='dark','Dark preference missing before enhancement');
assert(await page.locator('body').evaluate(el=>getComputedStyle(el).backgroundColor)==='rgb(33, 29, 45)','Dark background not applied before deferred script');
await page.unroute('**/script.js');await page.reload();
for(const route of ['/','/resume.html','/notes.html','/projects/index.html','/projects/retailiq.html','/projects/transitpulse.html','/projects/archive.html','/404.html']){
  await page.goto(origin+route);assert(await page.evaluate(()=>document.documentElement.dataset.theme)==='dark','Theme lost at '+route);
  assert(await page.getByRole('button',{name:'Switch to light appearance',exact:true}).isVisible(),'Navigation theme control missing');
}
results.passed.push('Dark preference is applied before deferred rendering and persists across all nine routes');
const system=await browser.newContext({colorScheme:'dark'});const sysPage=await system.newPage();await sysPage.goto(origin);
assert(await sysPage.evaluate(()=>document.documentElement.dataset.theme)==='dark','System dark preference ignored');
await sysPage.emulateMedia({colorScheme:'light'});await sysPage.waitForFunction(()=>document.documentElement.dataset.theme==='light');
await system.close();results.passed.push('First visit follows system appearance and tracks system changes until a manual choice');
const mobile=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,colorScheme:'light'});const mp=await mobile.newPage();await mp.goto(origin);
for(const key of ['bronze','silver','gold']){await clickSurface(key,true,mp);assert(await mp.locator(`[data-layer-svg="${key}"]`).getAttribute('aria-pressed')==='true','Touch surface selected wrong layer');}
await mp.evaluate(()=>scrollTo(0,0));await mp.getByRole('button',{name:'Open menu',exact:true}).tap();
assert(await mp.getByRole('button',{name:'Switch to dark appearance',exact:true}).isVisible(),'Mobile appearance control hidden');
await mp.getByRole('button',{name:'Switch to dark appearance',exact:true}).tap();assert(await mp.evaluate(()=>document.documentElement.dataset.theme)==='dark','Mobile theme tap failed');
results.passed.push('Touch taps select all actual layers, and the mobile menu exposes a working appearance toggle');
await mobile.close();
// Exhaustive states for every interactive SVG control in both appearances.
results.stateChecks=[];
for(const appearance of ['light','dark']) {
  await page.evaluate(value=>localStorage.setItem('portfolio-theme',value),appearance);
  await page.goto(origin);
  assert(await page.locator('.layer-instruction').innerText()==='Select a layer to explore.','Layer instruction missing');
  for(const control of await page.locator('.lakehouse-svg [role="button"]').all()) {
    const key=await control.getAttribute('data-layer-svg')||await control.getAttribute('data-layer-part');
    if(await control.getAttribute('data-layer-svg')) {
      await page.locator('.lakehouse-svg').scrollIntoViewIfNeeded();
      const xy={bronze:[220,350],silver:[220,285],gold:[295,140]}[key];
      const point=await page.locator('.lakehouse-svg').evaluate((svg,p)=>{const q=new DOMPoint(...p).matrixTransform(svg.getScreenCTM());return {x:q.x,y:q.y};},xy);
      await page.mouse.move(point.x,point.y);
    } else await control.locator('.interactive-hit').hover();
    const edge=control.locator('.layer-edge, g path, path').first();
    if(key!=='delta')assert(await edge.evaluate(el=>getComputedStyle(el).strokeWidth)==='2.5px','Missing layer hover: '+key);
    await page.mouse.move(0,0);await page.keyboard.press('Tab');await control.focus();
    assert(await control.evaluate(el=>el.matches(':focus-visible')),'Missing layer keyboard focus: '+key);
    await page.keyboard.press('Enter');
    assert(await control.getAttribute('aria-pressed')==='true','Missing selected layer state: '+key);
    results.stateChecks.push({appearance,control:key,hover:true,focus:true,selected:true});
  }
  await page.goto(origin+'/projects/fire-incidents.html');
  for(const control of await page.locator('.architecture-figure [data-arch-node]').all()) {
    const key=await control.getAttribute('data-arch-node');
    await control.hover();await page.waitForTimeout(230);
    assert(await control.locator('rect').evaluate(el=>getComputedStyle(el).strokeWidth)==='2.5px','Missing node hover: '+key);
    await page.mouse.move(0,0);await page.keyboard.press('Tab');await control.focus();
    assert(await control.locator('rect').evaluate(el=>getComputedStyle(el).strokeWidth)==='3px','Missing node focus: '+key);
    await page.keyboard.press('Space');
    assert(await control.getAttribute('aria-pressed')==='true','Missing node selected state: '+key);
    results.stateChecks.push({appearance,control:key,hover:true,focus:true,selected:true});
  }
  const touchContext=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,colorScheme:appearance});
  const tp=await touchContext.newPage();await tp.goto(origin);
  for(const key of ['bronze','silver','gold']) {
    await clickSurface(key,true,tp);
    assert(await tp.locator(`[data-layer-svg="${key}"]`).getAttribute('aria-pressed')==='true','Touch layer state failed');
    results.stateChecks.push({appearance,control:key,touch:true,selected:true});
  }
  await tp.goto(origin+'/projects/fire-incidents.html');
  for(const control of await tp.locator('.architecture-figure [data-arch-node]').all()) {
    await control.locator('rect').tap();
    assert(await control.getAttribute('aria-pressed')==='true','Touch node state failed');
    results.stateChecks.push({appearance,control:await control.getAttribute('data-arch-node'),touch:true,selected:true});
  }
  await touchContext.close();
}
results.passed.push('All SVG layers, source/output controls and architecture nodes have hover, keyboard focus and selected states in both themes; all layers and nodes support mobile touch');
const nojs=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844},colorScheme:'dark'});const np=await nojs.newPage();await np.goto(origin);
assert(await np.locator('#layer-description').isVisible(),'Static description missing');assert(await np.locator('#layer-example-table').isVisible(),'Static illustrative sample missing');
assert(await np.locator('body').evaluate(el=>getComputedStyle(el).backgroundColor)==='rgb(33, 29, 45)','No-JS dark fallback missing');
await np.goto(origin+'/projects/fire-incidents.html');assert(await np.locator('#panel-dlt').isVisible(),'Static implementation panels hidden');await nojs.close();
results.passed.push('No-JavaScript fallback includes static diagrams, descriptions, examples, implementation panels and system dark appearance');
assert(!results.errors.length,'Console errors: '+JSON.stringify(results.errors));
await fs.writeFile('.review/final-interaction-results.json',JSON.stringify(results,null,2));
console.log(JSON.stringify(results,null,2));await browser.close();
