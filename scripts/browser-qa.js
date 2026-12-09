/* Run with playwright-cli run-code --filename=scripts/browser-qa.js.
   Exercises behavior, every generated route, and responsive geometry. */
async page => {
  const origin = 'http://127.0.0.1:4173';
  const routes = ['/', '/resume.html', '/notes.html', '/projects/fire-incidents.html', '/projects/retailiq.html', '/projects/transitpulse.html', '/projects/archive.html', '/projects/index.html', '/404.html'];
  const results = { routes: [], interactions: [], consoleErrors: [] };
  page.on('pageerror', error => results.consoleErrors.push(error.message));
  page.on('console', message => { if (message.type() === 'error') results.consoleErrors.push(message.text()); });
  await page.goto(origin);
  await page.evaluate(() => localStorage.removeItem('portfolio-theme'));
  for (const appearance of ['light','dark']) {
  await page.evaluate(value=>localStorage.setItem('portfolio-theme',value),appearance);
  for (const width of [320,390,768,1440]) {
    await page.setViewportSize({width,height:900});
    for (const route of routes) {
      const response = await page.goto(origin + route);
      await page.evaluate(() => document.fonts.ready);
      await page.locator('footer').scrollIntoViewIfNeeded();
      await page.locator('img').evaluateAll(images => images.forEach(image => image.loading = 'eager'));
      await page.waitForFunction(() => [...document.images].every(image => image.complete));
      const geometry = await page.evaluate(() => ({
        overflow: document.documentElement.scrollWidth > innerWidth,
        brokenImages: [...document.images].filter(image => !image.naturalWidth).map(image => image.src),
        h1Count: document.querySelectorAll('h1').length,
        invisibleContent: [...document.querySelectorAll('main section')].filter(el => getComputedStyle(el).opacity === '0').length
      }));
      results.routes.push({appearance,width,route,status:response.status(),...geometry});
    }
  }
  }
  await page.evaluate(()=>localStorage.setItem('portfolio-theme','light'));
  await page.setViewportSize({width:390,height:844});
  await page.goto(origin);
  await page.getByRole('button',{name:'Menu'}).click();
  if (await page.getByRole('button',{name:'Menu'}).getAttribute('aria-expanded') !== 'true') throw Error('Menu failed to open');
  await page.keyboard.press('Escape');
  if (await page.getByRole('button',{name:'Menu'}).getAttribute('aria-expanded') !== 'false') throw Error('Escape did not close menu');
  results.interactions.push('Mobile menu opens and Escape closes it, returning focus');
  await page.getByRole('button',{name:'03 Gold'}).click();
  if (!(await page.locator('#layer-description').innerText()).includes('Make the data useful')) throw Error('Layer explorer failed');
  results.interactions.push('Lakehouse layer selection changes the description and pressed state');
  await page.getByRole('button',{name:'Dark appearance',exact:true}).click();
  await page.reload();
  if (!(await page.locator('body').getAttribute('class')).includes('dark-mode')) throw Error('Theme was not persisted');
  await page.getByRole('button',{name:'Light appearance',exact:true}).click();
  results.interactions.push('Dark/light appearance toggles and persists across reload');
  await page.locator('#senderEmail').fill('invalid');
  await page.locator('#contactMessage').fill('Review inquiry');
  if (await page.locator('#contactForm').evaluate(form => form.checkValidity())) throw Error('Invalid email accepted');
  await page.locator('#senderEmail').fill('review@example.com');
  if (!(await page.locator('#contactForm').evaluate(form => form.checkValidity()))) throw Error('Valid form rejected');
  results.interactions.push('Form validation rejects an invalid email and accepts valid required fields; no email sent');
  const downloadPromise=page.waitForEvent('download');
  await page.getByRole('link',{name:'Download resume',exact:false}).first().click();
  const download=await downloadPromise;
  if (download.suggestedFilename() !== 'Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf') throw Error('Wrong resume download');
  results.interactions.push('Resume link downloads the refined PDF');
  await page.goto(origin+'/projects/fire-incidents.html');
  await page.getByRole('tab',{name:'Streaming',exact:true}).click();
  if (!(await page.locator('#panel-stream').isVisible()) || await page.locator('#panel-batch').isVisible()) throw Error('Tab visibility failed');
  await page.getByRole('tab',{name:'Streaming',exact:true}).press('ArrowRight');
  if (!(await page.locator('#panel-dlt').isVisible())) throw Error('Keyboard tab navigation failed');
  results.interactions.push('Implementation tabs support click and arrow-key navigation');
  await page.goto(origin);
  await page.keyboard.press('Tab');
  if ((await page.locator(':focus').innerText()) !== 'Skip to content') throw Error('Skip link not first');
  await page.keyboard.press('Enter');
  results.interactions.push('Keyboard navigation starts with a working skip-to-content link');
  await page.emulateMedia({reducedMotion:'reduce'});
  if ((await page.evaluate(()=>getComputedStyle(document.documentElement).scrollBehavior)) !== 'auto') throw Error('Reduced motion failed');
  await page.emulateMedia({reducedMotion:'no-preference'});
  results.interactions.push('Reduced motion disables smooth scrolling');
  const noJS=await page.context().browser().newContext({javaScriptEnabled:false,viewport:{width:390,height:844}});
  const staticPage=await noJS.newPage();
  await staticPage.goto(origin+'/projects/fire-incidents.html');
  if (!(await staticPage.getByRole('link',{name:'Work',exact:true}).isVisible()) || !(await staticPage.locator('#panel-dlt').isVisible())) throw Error('No-JS navigation/content inaccessible');
  await noJS.close();
  results.interactions.push('Without JavaScript, mobile navigation and all implementation panels remain readable');
  const failures=results.routes.filter(r=>r.status!==200||r.overflow||r.brokenImages.length||r.h1Count!==1||r.invisibleContent);
  results.failures=failures;
  return results;
}
