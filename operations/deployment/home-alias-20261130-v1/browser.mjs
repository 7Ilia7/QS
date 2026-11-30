import {chromium} from '/Users/a1/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

const out=process.argv[2];
assert(out, 'Provide external evidence directory');
const origin='http://127.0.0.1:8071';
const result={scope:'Owned local Chrome only; no form actions or external forwarding',checks:[],blocked:[],forwarded:[],screenshots:[]};
let browser, context;
try {
  browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});
  context=await browser.newContext({viewport:{width:1440,height:1000},serviceWorkers:'block'});
  await context.route('**/*',async route=>{
    const req=route.request(),u=new URL(req.url());
    if(u.origin===origin&&['GET','HEAD'].includes(req.method())&&!u.pathname.startsWith('/api/')) {
      result.forwarded.push({path:u.pathname,method:req.method()});return route.continue();
    }
    result.blocked.push({origin:u.origin,path:u.pathname,method:req.method()});return route.abort();
  });
  const page=await context.newPage();
  page.setDefaultTimeout(10000);
  for (const [width,height,label] of [[1440,1000,'desktop'],[390,844,'mobile']]) {
    await page.setViewportSize({width,height});
    const response=await page.goto(origin+'/home/?x=1&x=2&a=%2F',{waitUntil:'load'});
    assert.equal(response.status(),200);
    assert.equal(page.url(),origin+'/?x=1&x=2&a=%2F');
    assert.equal((await response.request().redirectedFrom().response()).status(),308);
    assert(await page.locator('h1').isVisible());
    const heading=await page.locator('h1').innerText();
    assert(heading.length>10);
    assert.equal(await page.evaluate(()=>window.QS_SITE_CONFIG.measurement.enabled),false);
    assert.equal(await page.locator('script[src*="googletagmanager"]').count(),0);
    await page.screenshot({path:path.join(out,label+'.png')});
    result.screenshots.push(label+'.png');
    result.checks.push({name:label+' actual home alias -> site',result:'PASS',heading,finalPath:new URL(page.url()).pathname,queryPreserved:true,analyticsDisabled:true});
  }
  const root=await page.goto(origin+'/',{waitUntil:'load'});
  assert.equal(root.status(),200);assert(await page.locator('h1').isVisible());
  result.checks.push({name:'Direct / opens actual landing',result:'PASS'});
  const privacy=await page.goto(origin+'/privacy.html',{waitUntil:'load'});
  assert.equal(privacy.status(),200);assert(await page.locator('h1').isVisible());
  result.checks.push({name:'Privacy stays a distinct real page',result:'PASS'});
  assert(result.forwarded.every(x=>['GET','HEAD'].includes(x.method)));
  assert(!result.blocked.some(x=>!['GET','HEAD'].includes(x.method)));
  assert(!result.forwarded.some(x=>x.path.startsWith('/api/')));
  result.result='PASS';result.productPOSTs=0;result.externalForwarded=0;
} catch(error) {
  result.result='FAIL';result.error={name:error.name,message:error.message};process.exitCode=1;
} finally {
  if(context)await context.close();if(browser)await browser.close();
  result.cleanup={ownedContextClosed:true,userTabsUntouched:true,previewKeptRunning:true};
  fs.writeFileSync(path.join(out,'browser-results.json'),JSON.stringify(result,null,2)+'\n');
  console.log(JSON.stringify({result:result.result,checks:result.checks,blocked:result.blocked,error:result.error}));
}
