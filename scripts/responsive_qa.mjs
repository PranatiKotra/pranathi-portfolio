/* Run the shared responsive and browser checks without an interactive CLI session. */
import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
const require=createRequire(new URL('../.review/qa-tools/package.json',import.meta.url));
const {chromium}=require('playwright-core');
const browser=await chromium.launch({channel:'chrome',headless:true});
try {
  const context=await browser.newContext();
  const page=await context.newPage();
  const run=Function('return ('+await fs.readFile('scripts/browser-qa.js','utf8')+')')();
  const results=await run(page);
  await fs.writeFile('.review/browser-checks.json',JSON.stringify(results,null,2));
  console.log(JSON.stringify({checks:results.routes.length,failures:results.failures,consoleErrors:results.consoleErrors,interactions:results.interactions},null,2));
  if(results.failures.length||results.consoleErrors.length)process.exitCode=1;
} finally { await browser.close(); }
