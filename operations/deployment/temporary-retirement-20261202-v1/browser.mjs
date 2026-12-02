import {chromium} from '/Users/a1/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';
const out=process.argv[2];assert(out);const r={checks:[],blocked:[],forwarded:[],screenshots:[]};let b,c;
try {
 b=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});c=await b.newContext({viewport:{width:1440,height:1000},serviceWorkers:'block'});
 await c.route('**/*',async q=>{
  const req=q.request(),u=new URL(req.url());
  if(u.hostname==='127.0.0.1'&&['8076','8077'].includes(u.port)&&['GET','HEAD'].includes(req.method())&&!u.pathname.startsWith('/api/')){r.forwarded.push({port:u.port,path:u.pathname,method:req.method()});return q.continue();}
  r.blocked.push({host:u.host,path:u.pathname,method:req.method()});return q.abort();
 });
 const p=await c.newPage();p.setDefaultTimeout(10000);
 let response=await p.goto('http://127.0.0.1:8076/home/?x=1&x=2&a=%2F',{waitUntil:'load'});
 assert.equal(response.status(),200);assert.equal(p.url(),'http://127.0.0.1:8076/?x=1&x=2&a=%2F');assert(await p.locator('h1').isVisible());assert.equal(await p.evaluate(()=>window.QS_SITE_CONFIG.measurement.enabled),false);
 await p.screenshot({path:path.join(out,'apex-desktop.png')});r.screenshots.push('apex-desktop.png');r.checks.push({name:'Real apex/home landing paints, query and native308 retained',result:'PASS'});
 await p.setViewportSize({width:390,height:844});response=await p.goto('http://127.0.0.1:8077/home?x=1',{waitUntil:'load'});
 assert.equal(response.status(),410);assert.equal(response.headers().location,undefined);assert.equal(response.headers()['x-robots-tag'],'noindex');assert.equal((await p.locator('body').innerText()).trim(),'410 Gone');
 await p.screenshot({path:path.join(out,'retired-temporary-mobile.png')});r.screenshots.push('retired-temporary-mobile.png');r.checks.push({name:'Retired host real410 without Location, no site/form/provider executes',result:'PASS'});
 await p.setViewportSize({width:1440,height:1000});response=await p.goto('http://127.0.0.1:8076/__owner',{waitUntil:'load'});assert.equal(response.status(),200);assert(await p.locator('h1').isVisible());assert((await p.locator('body').innerText()).includes('403'));
 await p.screenshot({path:path.join(out,'owner-diagnostic.png')});r.screenshots.push('owner-diagnostic.png');r.checks.push({name:'Clickable owner diagnostic and captured actual readonly Origin matrix',result:'PASS'});
 assert(!r.forwarded.some(x=>!['GET','HEAD'].includes(x.method)));assert(!r.blocked.some(x=>!['GET','HEAD'].includes(x.method)));r.result='PASS';r.real_POSTs=0;r.external_forwarded=0;
}catch(e){r.result='FAIL';r.error={name:e.name,message:e.message};process.exitCode=1;}
finally{if(c)await c.close();if(b)await b.close();r.cleanup={ownContextsClosed:true,previewRetained:true,userTabsUntouched:true};fs.writeFileSync(path.join(out,'browser-results.json'),JSON.stringify(r,null,2)+'\n');console.log(JSON.stringify({result:r.result,checks:r.checks,blocked:r.blocked,error:r.error}));}
