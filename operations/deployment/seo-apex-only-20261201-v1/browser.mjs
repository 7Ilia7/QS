import {chromium} from '/Users/a1/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';
const output=process.argv[2];assert(output);
const result={scope:'Actual two local Caddy owner views; owned Chrome; no real provider or forms',checks:[],blocked:[],forwarded:[],screenshots:[]};let browser,context;
try {
 browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});
 context=await browser.newContext({viewport:{width:1440,height:1000},serviceWorkers:'block'});
 await context.route('**/*',async route=>{
  const r=route.request(),u=new URL(r.url());
  if(u.hostname==='127.0.0.1'&&['8073','8074'].includes(u.port)&&['GET','HEAD'].includes(r.method())&&!u.pathname.startsWith('/api/')) {result.forwarded.push({port:u.port,path:u.pathname,method:r.method()});return route.continue();}
  result.blocked.push({origin:u.origin,path:u.pathname,method:r.method()});return route.abort();
 });
 const p=await context.newPage();p.setDefaultTimeout(10000);
 for (const [port,label,width,height] of [[8073,'apex',1440,1000],[8074,'temporary',390,844]]) {
  await p.setViewportSize({width,height});const response=await p.goto(`http://127.0.0.1:${port}/home/?x=1&x=2&a=%2F`,{waitUntil:'load'});
  assert.equal(response.status(),200);assert.equal(new URL(p.url()).pathname,'/');assert.equal(new URL(p.url()).search,'?x=1&x=2&a=%2F');
  assert.equal(response.headers()['x-robots-tag'],port===8074?'noindex':undefined);
  assert.equal((await response.request().redirectedFrom().response()).status(),308);
  assert(await p.locator('h1').isVisible());assert.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://qshair.com.ua/');
  assert.equal(await p.locator('meta[name=robots]').getAttribute('content'),'index, follow');
  assert.equal(await p.evaluate(()=>window.QS_SITE_CONFIG.measurement.enabled),false);
  assert.equal(await p.locator('script[src*="googletagmanager"]').count(),0);
  await p.screenshot({path:path.join(output,label+'.png')});result.screenshots.push(label+'.png');
  const privacy=await p.goto(`http://127.0.0.1:${port}/privacy.html`,{waitUntil:'load'});assert.equal(privacy.status(),200);
  assert.equal(privacy.headers()['x-robots-tag'],port===8074?'noindex':undefined);assert.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://qshair.com.ua/privacy.html');
  result.checks.push({name:label+' actual landing/home/query/privacy and header scope',result:'PASS',width,height});
 }
 await p.setViewportSize({width:1440,height:1000});const headers=await p.goto('http://127.0.0.1:8073/__headers',{waitUntil:'load'});assert.equal(headers.status(),200);
 assert(await p.locator('h1').isVisible());assert((await p.locator('body').innerText()).includes('X-Robots-Tag'));
 await p.screenshot({path:path.join(output,'headers.png')});result.screenshots.push('headers.png');result.checks.push({name:'Clickable captured actual-header comparison page',result:'PASS'});
 assert(result.forwarded.every(x=>['GET','HEAD'].includes(x.method)));assert(!result.blocked.some(x=>!['GET','HEAD'].includes(x.method)));
 result.result='PASS';result.real_POSTs=0;result.external_forwarded=0;
}catch(e){result.result='FAIL';result.error={name:e.name,message:e.message};process.exitCode=1;}
finally{if(context)await context.close();if(browser)await browser.close();result.cleanup={ownedContextsClosed:true,userTabsUntouched:true,previewKeptRunning:true};fs.writeFileSync(path.join(output,'browser-results.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify({result:result.result,checks:result.checks,error:result.error,blocked:result.blocked}));}
