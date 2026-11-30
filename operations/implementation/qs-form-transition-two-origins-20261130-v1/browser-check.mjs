import {chromium} from '/Users/a1/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
const root=path.resolve(import.meta.dirname,'../../..'),out=path.resolve(root,'..');
const runtime=JSON.parse(fs.readFileSync(path.join(out,'preview-runtime.json')));
const allowed=new Set(runtime.origins.map(r=>'http://127.0.0.1:'+r.port));
const browser=await chromium.launch({headless:true,channel:'chrome'});
const results=[];let blocked=0;
try {
  for (const [i,entry] of runtime.origins.entries()) {
    const context=await browser.newContext({viewport:i?{width:390,height:844}:{width:1440,height:1000},reducedMotion:'reduce',serviceWorkers:'block'});
    await context.route('**/*',route=>{
      if (!allowed.has(new URL(route.request().url()).origin)) {blocked++;return route.abort();}
      return route.continue();
    });
    const page=await context.newPage();
    await page.goto(entry.url,{waitUntil:'domcontentloaded'});
    assert.match(await page.locator('header').innerText(),/LOCAL MOCK/);
    const iframe=page.frameLocator('iframe[title="QS локальна форма"]');
    await iframe.locator('#calc-booking').click();
    await iframe.locator('#callback-estimate-support').getByText('До заявки буде додано цей розрахунок роботи.',{exact:false}).waitFor();
    await iframe.locator('#callback-phone').fill('+380000000001');
    await iframe.locator('#callback-name').fill('LOCAL MOCK ONLY');
    await iframe.locator('#callback-form input[name="consent"]').check();
    const responsePromise=page.waitForResponse(r=>new URL(r.url()).pathname==='/api/forms' && r.request().method()==='POST');
    await iframe.locator('#callback-form button[type="submit"]').click();
    const response=await responsePromise,body=await response.json(),sent=response.request().postDataJSON();
    assert.equal(response.status(),200);assert.equal(body.status,'delivered');assert.equal(body.request_id,sent.request_id);
    assert.deepEqual(sent.estimate,{version:1,master:'master',grams:100,removal:false});
    assert.equal(response.headers()['x-qs-preview-mode'],'LOCAL-MOCK-NO-DELIVERY');
    assert.equal(await iframe.locator('#callback-form .form-status').innerText(),'Заявку на дзвінок доставлено студії. Очікуйте зворотного зв’язку; дату запису ще не підтверджено.');
    await iframe.locator('#callback-form .form-status').scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(out,`browser-${i?'new-mobile':'old-desktop'}.png`),fullPage:false});
    results.push({simulated_origin:entry.simulated_origin,url:entry.url,viewport:i?'390x844':'1440x1000',mode:runtime.mode,callback_http:response.status(),estimate_valid:true,matching_receipt:true,real_delivery:false});
    await context.close();
  }
  fs.writeFileSync(path.join(out,'browser-results.json'),JSON.stringify({status:'PASS',tier:'REAL LOCAL BROWSER / SIMULATED ORIGIN / MOCK SENDER',scenarios:results,external_requests_forwarded:0,blocked_external_requests:blocked,real_submissions:0},null,2)+'\n');
  console.log(JSON.stringify({status:'PASS',scenarios:results.length,external_forwarded:0,real_submissions:0}));
} finally {await browser.close();}
