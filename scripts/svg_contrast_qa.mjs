import {createRequire} from 'node:module';import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));const {chromium}=require('playwright-core');
const browser=await chromium.launch({channel:'chrome',headless:true});const results=[];
for(const appearance of ['light','dark']){
 const context=await browser.newContext();await context.addInitScript(value=>localStorage.setItem('portfolio-theme',value),appearance);const page=await context.newPage();
 for(const route of ['/','/projects/fire-incidents.html','/projects/retailiq.html']){
  await page.goto('http://127.0.0.1:4173'+route);
  const checks=await page.evaluate(()=>{
   const rgb=color=>{if(color.startsWith('#'))return [1,3,5].map(index=>parseInt(color.slice(index,index+2),16));const values=color.match(/[\d.]+/g);return values?.slice(0,3).map(Number);};
   const luminance=color=>rgb(color).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((n,v,i)=>n+v*[.2126,.7152,.0722][i],0);
   const ratio=(a,b)=>{const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);};
   return [...document.querySelectorAll('.lakehouse-svg text,.fire-svg text,.retail-svg text')].map(text=>{
    const foreground=getComputedStyle(text).fill;const layer=text.closest('[data-layer-svg]'),node=text.closest('.arch-node');let backgrounds=[];
    if(layer)backgrounds=[...layer.querySelectorAll('.layer-edge')].map(p=>getComputedStyle(p).fill);
    else if(node)backgrounds=[getComputedStyle(node.querySelector('rect')).fill];
    else {
     const svg=text.closest('svg');const canvas=svg.querySelector(':scope>rect');
     backgrounds=[canvas?getComputedStyle(canvas).fill:getComputedStyle(document.body).backgroundColor];
     if(svg.classList.contains('retail-svg'))backgrounds.push(getComputedStyle(document.querySelector('.scope-notice')).getPropertyValue('--paper').trim());
    }
    backgrounds=backgrounds.filter(value=>value!=='none'&&value!=='transparent');
    return {text:text.textContent.trim(),ratio:Math.min(...backgrounds.map(background=>ratio(foreground,background))),foreground,backgrounds};
   });
  });
  results.push({appearance,route,minimum:Math.min(...checks.map(x=>x.ratio)),checks});
 }
 await context.close();
}
await browser.close();await fs.writeFile('.review/svg-contrast-results.json',JSON.stringify(results,null,2));
console.log(JSON.stringify(results.map(({appearance,route,minimum})=>({appearance,route,minimum})),null,2));
if(results.some(r=>r.minimum<4.5))process.exitCode=1;
