/* Original-resolution review captures. Review-only dependencies, no site changes. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');
const browser=await chromium.launch({channel:'chrome',headless:true});
const dir='Pranathi_Portfolio_Offline_Review/screenshots';await fs.mkdir(dir,{recursive:true});
const routes=[['home','/'],['fire-case-study','/projects/fire-incidents.html'],['retailiq-planned','/projects/retailiq.html'],['transitpulse-concept','/projects/transitpulse.html'],['academic-archive','/projects/archive.html'],['project-gallery','/projects/index.html'],['engineering-notes','/notes.html'],['resume','/resume.html'],['404','/404.html']];
const manifest=[];
for(const [device,width,height] of [['desktop',1440,1000],['tablet',768,1024],['mobile',390,844]]){
  for(const appearance of ['light','dark']){
    const context=await browser.newContext({viewport:{width,height},deviceScaleFactor:1});
    if(appearance==='dark')await context.addInitScript(()=>localStorage.setItem('portfolio-theme','dark'));
    const page=await context.newPage();
    for(const [name,route] of routes){
      await page.goto('http://127.0.0.1:4173'+route);await page.evaluate(()=>document.fonts.ready);
      await page.locator('img').evaluateAll(images=>images.forEach(i=>i.loading='eager'));
      await page.waitForFunction(()=>[...document.images].every(i=>i.complete));
      await page.evaluate(()=>scrollTo(0,0));
      const filename=`${name}-${device}-${appearance}-full.png`;
      await page.screenshot({path:`${dir}/${filename}`,fullPage:true});
      manifest.push({file:filename,page:name,device,appearance,width,height,kind:'full'});
      if(name==='home'){
        const hero=`home-${device}-${appearance}-hero.png`;
        await page.screenshot({path:`${dir}/${hero}`});manifest.push({file:hero,page:name,device,appearance,width,height,kind:'hero'});
        // Section captures omit fixed chrome so it cannot obscure the section.
        await page.locator('.site-header').evaluate(el=>el.style.position='static');
        await page.locator('.skip-link').evaluate(el=>el.style.visibility='hidden');
        for(const id of ['projects','experience','skills','certifications','about','notes','contact']){
          const file=`section-${id}-${device}-${appearance}.png`;
          await page.locator('#'+id).screenshot({path:`${dir}/${file}`});
          manifest.push({file,page:id,device,appearance,width,height,kind:'section'});
        }
        await page.locator('.site-header').evaluate(el=>el.style.removeProperty('position'));
        await page.locator('.skip-link').evaluate(el=>el.style.removeProperty('visibility'));
        if(device==='mobile'){
          await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(150);
          await page.getByRole('button',{name:'Menu'}).click();
          const file=`navigation-mobile-${appearance}.png`;await page.screenshot({path:`${dir}/${file}`});
          manifest.push({file,page:'navigation',device,appearance,width,height,kind:'interaction'});
        }
      }
      if(name==='fire-case-study'&&device==='desktop'&&appearance==='light'){
        for(const label of ['Streaming','Declarative pipelines']){
          await page.getByRole('tab',{name:label,exact:true}).click();
          const file=`fire-interaction-${label==='Streaming'?'streaming':'dlt'}.png`;
          await page.locator('.implementation-explorer').screenshot({path:`${dir}/${file}`});
          manifest.push({file,page:'fire-case-study',device,appearance,width,height,kind:'interaction'});
        }
      }
    }
    await context.close();
  }
}
// The pre-redesign backup is unchanged and fully revealed through its own code.
const context=await browser.newContext();const page=await context.newPage();
for(const [device,width,height] of [['desktop',1440,1000],['mobile',390,844]]){
  await page.setViewportSize({width,height});await page.goto('http://127.0.0.1:4173/.review/original/index.html');
  await page.locator('img').evaluateAll(images=>images.forEach(i=>i.loading='eager'));
  for(const el of await page.locator('.reveal').all()){await el.scrollIntoViewIfNeeded();await page.waitForTimeout(160);}
  await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(350);
  for(const full of [true,false]){
    const file=`original-${device}-${full?'full':'hero'}.png`;
    await page.screenshot({path:`${dir}/${file}`,fullPage:full});manifest.push({file,page:'original',device,appearance:'light',width,height,kind:full?'full':'hero'});
  }
}
await browser.close();await fs.writeFile('Pranathi_Portfolio_Offline_Review/screenshot-manifest.json',JSON.stringify(manifest,null,2));
console.log(`Captured ${manifest.length} PNGs across all pages, three viewport sizes, light and dark appearance.`);
