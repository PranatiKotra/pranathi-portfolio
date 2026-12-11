/* Chrome + WebKit: rendered SVG icons and real mobile-menu behavior. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
import path from 'node:path';
process.env.PLAYWRIGHT_BROWSERS_PATH=path.resolve('.review/browser-engines');
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium,webkit}=require('playwright-core');
const origin=process.env.PORTFOLIO_ORIGIN||'http://127.0.0.1:4173';
const dir='.review/ui-consistency';await fs.mkdir(dir,{recursive:true});
const routes=['/','/resume.html','/notes.html','/projects/fire-incidents.html','/projects/retailiq.html','/projects/transitpulse.html','/projects/archive.html','/projects/index.html','/404.html'];
const results={routes:[],menuChecks:[],dynamicIcons:[],errors:[],screenshots:[]};
const assert=(v,m)=>{if(!v)throw Error(m);};
async function icons(page){
 return page.evaluate(()=>{
  const glyphs=/[\u2190-\u21ff\ufe0f\u{1f300}-\u{1faff}]/u;
  const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let node;
  while(node=walker.nextNode())if(!node.parentElement.closest('script,style,pre,code')&&glyphs.test(node.textContent))throw Error('Text/emoji UI glyph remains: '+node.textContent);
  const rendered=[...document.querySelectorAll('.ui-icon')].filter(s=>getComputedStyle(s).display!=='none'&&s.getBoundingClientRect().width>0);
  for(const svg of rendered){
   const use=svg.querySelector('use'),box=use.getBBox();
   if(box.width<=0||box.height<=0||getComputedStyle(svg).stroke==='none')throw Error('SVG icon did not render');
   if(!use.getAttribute('href').startsWith('#ui-'))throw Error('External icon dependency');
   if(svg.getAttribute('aria-hidden')!=='true'||svg.getAttribute('focusable')!=='false')throw Error('Decorative icon semantics failed');
  }
  return rendered.length;
 });
}
for(const engine of ['chromium','webkit']){
 const browser=await (engine==='chromium'?chromium.launch({channel:'chrome',headless:true}):webkit.launch({headless:true}));
 for(const width of [320,390,768,1440])for(const appearance of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:appearance,hasTouch:width<700,deviceScaleFactor:1});
  const page=await context.newPage();page.on('pageerror',e=>results.errors.push({engine,message:e.message}));
  for(const route of routes){
   const r=await page.goto(origin+route);await page.evaluate(()=>document.fonts.ready);assert(r.status()===200,'Route failed '+route);
   const count=await icons(page);assert(count>0,'No local icons found');
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Page overflow');
   if(width<700){
    const toggle=page.getByRole('button',{name:'Open menu',exact:true});const head=await page.locator('.site-header').boundingBox();
    const brand=await page.locator('.site-header .brand').boundingBox(),control=await toggle.boundingBox();
    assert(Math.abs((brand.y+brand.height/2)-(control.y+control.height/2))<5,'Header controls wrapped onto a second row');
    await toggle.tap();assert(await page.getByRole('button',{name:'Close menu',exact:true}).getAttribute('aria-expanded')==='true','Open state incorrect');
    assert(await page.locator('.menu-toggle .icon-close').isVisible()&&!await page.locator('.menu-toggle .icon-menu').isVisible(),'Menu icon state incorrect');
    const expanded=await page.locator('.site-header').boundingBox();
    const menu=await page.locator('#site-nav').boundingBox();
    const openControl=await page.locator('.menu-toggle').boundingBox();
    assert(expanded.height>head.height&&menu.y+menu.height<=expanded.y+expanded.height,'Menu is detached from the header');
    assert(Math.abs(openControl.y-control.y)<1,'Opening the menu moved the header controls');
    assert(await page.locator('#site-nav').evaluate(e=>getComputedStyle(e).position==='static'),'Menu overlays the page');
    assert((await page.locator('main').boundingBox()).y>=expanded.y+expanded.height,'Menu overlaps page content');
    for(const link of await page.locator('#site-nav a').all()){
     const b=await link.boundingBox();assert(b&&b.x>=0&&b.x+b.width<=width&&b.height>=44,'Invalid navigation hit target');
    }
    await page.keyboard.press('Escape');assert(await toggle.getAttribute('aria-expanded')==='false','Escape failed');
    assert(await toggle.evaluate(e=>e===document.activeElement),'Escape did not restore focus');
    results.menuChecks.push({engine,width,appearance,route,open_close_escape:true,header_controls_stable:true,in_flow_navigation:true,touch_targets:true});
   }
   results.routes.push({engine,width,appearance,route,renderedIcons:count});
  }
  await page.goto(origin);await page.evaluate(()=>document.fonts.ready);
  if(width===390||width===1440){
   await page.evaluate(()=>scrollTo({top:0,behavior:'instant'}));
   const file=`${engine}-${width}-${appearance}-hero.png`;await page.screenshot({path:dir+'/'+file});results.screenshots.push(file);
  }
  if(width===390){
   const toggle=page.locator('.menu-toggle');await toggle.tap();
   const file=`${engine}-390-${appearance}-menu-open.png`;await page.screenshot({path:dir+'/'+file});results.screenshots.push(file);
   const nav=await page.locator('#site-nav').boundingBox();await page.touchscreen.tap(width-5,nav.y+nav.height+20);assert(await toggle.getAttribute('aria-expanded')==='false','Outside tap failed');
   await toggle.focus();await page.keyboard.press('Enter');await page.keyboard.press('Tab');assert(await page.locator('#site-nav a').first().evaluate(e=>e===document.activeElement),'Keyboard order failed');
   await Promise.all([page.waitForURL(url=>url.hash==='#projects',{waitUntil:'load'}),page.locator('#site-nav a').first().tap()]);assert(await toggle.getAttribute('aria-expanded')==='false','Navigation selection failed to close menu');
   await page.evaluate(()=>scrollTo({top:0,behavior:'instant'}));await toggle.tap();await page.locator('.hero-actions .primary').focus();assert(await toggle.getAttribute('aria-expanded')==='false','Focus leaving header did not close menu');
   await toggle.tap();await page.setViewportSize({width:1440,height:900});await page.waitForFunction(()=>document.querySelector('.menu-toggle').getAttribute('aria-expanded')==='false');assert(await page.locator('#site-nav').isVisible(),'Desktop breakpoint reset failed');
   await page.setViewportSize({width,height:900});await page.locator('#site-nav').waitFor({state:'hidden'});
   await toggle.tap();await page.locator('.appearance-toggle').tap();assert(await toggle.getAttribute('aria-expanded')==='true','Theme toggle disturbed menu state');await page.keyboard.press('Escape');
   results.menuChecks.push({engine,width,appearance,outside_tap:true,keyboard_order:true,selection_closes:true,focus_out:true,breakpoint_reset:true,theme_while_open:true});
  }
  await page.goto(origin+'/projects/fire-incidents.html');
  for(const control of await page.locator('.architecture-figure [data-arch-node]').all()){
   await control.locator('rect').click();assert(await page.locator('#architecture-source .ui-icon use').getAttribute('href')==='#ui-arrow-up-right','Dynamic diagram link lost its SVG');await icons(page);
  }
  results.dynamicIcons.push({engine,width,appearance,nodes:8});await context.close();
 }
 const noJS=await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false,colorScheme:'dark'});const np=await noJS.newPage();await np.goto(origin);assert(await np.locator('#site-nav').isVisible(),'No-JS navigation missing');await icons(np);await noJS.close();
 await browser.close();
}
assert(!results.errors.length,'Browser script errors');await fs.writeFile(dir+'/results.json',JSON.stringify(results,null,2));
console.log(JSON.stringify({engines:['Chrome','WebKit'],routes:results.routes.length,menuChecks:results.menuChecks.length,dynamicArchitectureSelections:results.dynamicIcons.reduce((sum,x)=>sum+x.nodes,0),errors:results.errors,screenshots:results.screenshots.length},null,2));
