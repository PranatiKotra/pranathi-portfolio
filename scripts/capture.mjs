/* Capture review artifacts with lazy images fully loaded. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');
const browser=await chromium.launch({channel:'chrome',headless:true});
const context=await browser.newContext();
const page=await context.newPage();
async function ready(){
  await page.evaluate(()=>document.fonts.ready);
  await page.locator('img').evaluateAll(images=>images.forEach(i=>i.loading='eager'));
  await page.waitForFunction(()=>[...document.images].every(i=>i.complete));
  await page.evaluate(()=>scrollTo(0,0));
}
for(const [label,width,height] of [['desktop',1440,1000],['tablet',768,1024],['mobile',390,844]]){
  await page.setViewportSize({width,height});
  await page.goto('http://127.0.0.1:4173/');await ready();
  await page.screenshot({path:`.review/screenshots/after-${label}.png`,fullPage:true});
  await page.screenshot({path:`.review/screenshots/after-${label}-hero.png`});
  for(const route of ['projects/fire-incidents','projects/retailiq','projects/transitpulse','projects/archive','notes','resume']){
    await page.goto(`http://127.0.0.1:4173/${route}.html`);await ready();
    await page.screenshot({path:`.review/screenshots/${route.replaceAll('/','-')}-${label}.png`,fullPage:true});
  }
}
await page.setViewportSize({width:1440,height:1000});await page.goto('http://127.0.0.1:4173/');
await page.getByRole('button',{name:'Dark appearance'}).click();await ready();
await page.screenshot({path:'.review/screenshots/after-dark-desktop.png',fullPage:true});
await page.getByRole('button',{name:'Light appearance'}).click();
// Local backup was copied before editing and preserves the old interaction code.
for(const [label,width,height] of [['desktop',1440,1000],['mobile',390,844]]){
  await page.setViewportSize({width,height});await page.goto('http://127.0.0.1:4173/.review/original/index.html');
  await page.evaluate(()=>document.fonts.ready);
  for(const element of await page.locator('.reveal').all()){
    await element.scrollIntoViewIfNeeded();
    await page.waitForTimeout(170);
  }
  await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(350);
  await page.screenshot({path:`.review/screenshots/before-${label}-complete.png`,fullPage:true});
  await page.screenshot({path:`.review/screenshots/before-${label}-hero.png`});
}
const photos=await page.locator('img').count();
await browser.close();console.log('Captured desktop, tablet, mobile, dark appearance and all case-study pages.');
