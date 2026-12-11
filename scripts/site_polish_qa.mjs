/* Whole-site consistency: social components, semantic actions, forms and print. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
import path from 'node:path';
process.env.PLAYWRIGHT_BROWSERS_PATH=path.resolve('.review/browser-engines');
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium,webkit}=require('playwright-core');
const {AxeBuilder}=require('@axe-core/playwright');
const origin=process.env.PORTFOLIO_ORIGIN||'http://127.0.0.1:4173';
const dir='.review/whole-site';await fs.mkdir(dir,{recursive:true});
const assert=(v,m)=>{if(!v)throw Error(m);};const results={origin,checks:[],errors:[]};
for(const engine of ['chromium','webkit']){
 const browser=await(engine==='chromium'?chromium.launch({channel:'chrome',headless:true}):webkit.launch({headless:true}));
 for(const width of [320,390,768,1440])for(const theme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height:1000},colorScheme:theme});const page=await context.newPage();page.on('pageerror',e=>results.errors.push(e.message));
  await page.goto(origin);await page.evaluate(()=>document.fonts.ready);
  for(const a of await page.locator('.social-links a').all()){assert(await a.locator('svg').count()===1,'Social icon missing');assert((await a.boundingBox()).height>=44,'Social touch target too small');}
  assert(await page.locator('.hero-actions .primary use').getAttribute('href')==='#ui-arrow-right','Internal action uses external-link icon');
  assert(await page.locator('.contact-email use').getAttribute('href')==='#ui-mail','Email action icon mismatch');
  if(width<=700)for(const control of await page.locator('#contactForm input,#contactForm textarea,#contactForm select').all())assert(+await control.evaluate(e=>parseFloat(getComputedStyle(e).fontSize))>=16,'iPhone form auto-zoom risk');
  const toggle=page.locator('.footer-actions [data-theme-toggle]');const oldTheme=await page.locator('html').getAttribute('data-theme');
  await toggle.click();const next=oldTheme==='dark'?'light':'dark';assert(await page.locator('html').getAttribute('data-theme')===next,'Footer theme toggle failed');
  assert(await toggle.locator(next==='dark'?'.icon-sun':'.icon-moon').isVisible(),'Footer icon is out of sync');await toggle.click();
  await page.locator('#contactForm [type="submit"]').click();assert(await page.locator('#senderEmail').evaluate(e=>e===document.activeElement),'First invalid field not focused');
  assert(await page.locator('#senderEmail-error').isVisible()&&await page.locator('#contactMessage-error').isVisible(),'Inline required errors missing');
  await page.locator('#senderEmail').fill('not-an-email');await page.locator('#contactMessage').fill('   ');await page.locator('#contactForm [type="submit"]').click();assert((await page.locator('#senderEmail-error').innerText()).includes('valid email'),'Invalid email feedback missing');
  await page.locator('#senderEmail').fill('review@example.com');await page.locator('#contactMessage').fill('Checking the portfolio UI.');
  assert(!await page.locator('#senderEmail-error').isVisible()&&!await page.locator('#contactMessage-error').isVisible(),'Resolved errors did not clear');assert(await page.locator('#contactForm').evaluate(e=>e.checkValidity()),'Valid form rejected');
  const axe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();assert(!axe.violations.length,'Form state accessibility failure');
  if(width===390||width===1440){
   await page.evaluate(()=>document.activeElement.blur());
   await page.locator('.contact-section').evaluate(e=>scrollTo({top:e.getBoundingClientRect().top+scrollY-110,behavior:'instant'}));
   await page.screenshot({path:dir+`/${engine}-${width}-${theme}-contact.png`});
   await page.locator('#contactForm').evaluate(e=>scrollTo({top:e.getBoundingClientRect().top+scrollY-110,behavior:'instant'}));
   await page.screenshot({path:dir+`/${engine}-${width}-${theme}-form.png`});
   await page.locator('.site-footer').screenshot({path:dir+`/${engine}-${width}-${theme}-footer.png`});
  }
  await page.goto(origin+'/resume.html');assert(await page.locator('.nav-resume').getAttribute('aria-current')==='page','Resume navigation location missing');assert(await page.locator('[data-print] use').getAttribute('href')==='#ui-printer','Print action lacks printer icon');
  for(const a of await page.locator('.social-links a').all())assert(await a.locator('svg').count()===1,'Resume social component differs');
  await page.emulateMedia({media:'print'});assert(await page.locator('body').evaluate(e=>getComputedStyle(e).getPropertyValue('--muted').trim())==='#625c70','Print palette inherits dark text tokens');assert(await page.locator('html').evaluate(e=>getComputedStyle(e).colorScheme)==='light','Print color scheme inconsistent');
  if(width===1440){await page.screenshot({path:dir+`/${engine}-${theme}-resume-print.png`,fullPage:true});}
  await page.emulateMedia({media:'screen'});await page.goto(origin+'/notes.html');assert(await page.locator('.footer-actions a').first().getAttribute('aria-current')==='page','Notes navigation location missing');
  results.checks.push({engine,width,theme,social_components:true,semantic_icons:true,inline_form_errors:true,valid_errors_clear:true,form_accessibility_violations:0,footer_theme_sync:true,print_palette:true,resume_and_notes_location:true});await context.close();
 }
 const noJS=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844},colorScheme:'dark'});const p=await noJS.newPage();await p.goto(origin);
 assert(!await p.locator('#contactForm input').isVisible(),'No-JS form fields can leak into a URL submission');assert(await p.locator('#contactForm noscript a').isVisible(),'No-JS direct-email fallback missing');await noJS.close();await browser.close();
}
assert(!results.errors.length,'Script errors');await fs.writeFile(dir+'/polish-'+(origin.startsWith('https')?'live':'local')+'.json',JSON.stringify(results,null,2));console.log(JSON.stringify({engines:2,contexts:results.checks.length,errors:results.errors,no_email_sent:true},null,2));
