/* Review-only dependencies live in .review/qa-tools, never in the site payload. */
import { createRequire } from 'node:module';
import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');
const {AxeBuilder}=require('@axe-core/playwright');
const browser=await chromium.launch({channel:'chrome',headless:true});
const origin='http://127.0.0.1:4173';
const routes=['/','/resume.html','/notes.html','/projects/fire-incidents.html','/projects/retailiq.html','/projects/transitpulse.html','/projects/archive.html', '/projects/index.html','/404.html'];
const results=[];
for(const width of [390,1440]){
for(const dark of [false,true]){
  const context=await browser.newContext({viewport:{width,height:1000}});
  const page=await context.newPage();
  if(dark) await context.addInitScript(()=>localStorage.setItem('portfolio-theme','dark'));
  for(const route of routes){
    await page.goto(origin+route);await page.evaluate(()=>document.fonts.ready);
    const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
    results.push({route,width,appearance:dark?'dark':'light',violations:result.violations.map(v=>({id:v.id,impact:v.impact,description:v.description,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})),incomplete:result.incomplete.map(v=>({id:v.id,nodes:v.nodes.length})),passes:result.passes.length});
  }
  await context.close();
}
}
await fs.writeFile('.review/accessibility.json',JSON.stringify(results,null,2));
console.log(JSON.stringify({pages:results.length,violations:results.filter(x=>x.violations.length)},null,2));
await browser.close();
if(results.some(result=>result.violations.length))process.exitCode=1;
