const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto');
const {create,validConfig}=require('../site/measurement-core.js');
const origin='https://quality.test',config={schema:2,mode:'production',origin,measurement:{enabled:true,ga4_id:'G-TEST1234',enhanced_measurement_disabled:true,ads_import_approved:false}};
const uuid='12345678-1234-4234-8234-123456789abc';
const confirmed={requestId:uuid,receiptId:'synthetic-local-receipt',type:'callback',status:'delivered',httpStatus:200};
const memory=()=>{const values=new Map();return {getItem:k=>values.get(k)??null,setItem:(k,v)=>values.set(k,String(v))};};
function setup(c=config,storage=memory(),session=memory()){
 const events=[],loads=[],stops=[];
 const core=create({config:c,origin,storage,session,hash:async s=>crypto.createHash('sha256').update(s).digest('hex'),load:x=>loads.push(x),send:(name,params)=>events.push({name,params}),stop:()=>stops.push(true)});
 return {core,events,loads,stops,storage,session};
}
const results=[];const pass=n=>results.push({scenario:n,result:'PASS'});
(async()=>{
 for(const c of [{...config,mode:'draft'},{...config,origin:'https://other.test'},{...config,measurement:{...config.measurement,enhanced_measurement_disabled:false}},{...config,measurement:{...config.measurement,enabled:false}},{...config,measurement:{...config.measurement,ga4_id:'G-<script>'}}]){
  const x=setup(c);assert.equal(validConfig(c,origin),false);x.core.choose(true,true);x.core.engagement('phone','contact');await x.core.confirmedDelivery(confirmed);assert.equal(x.loads.length,0);assert.equal(x.events.length,0);
 }pass('invalid/draft/disabled/wrong-origin configuration never loads or sends');
 const preview={...config,mode:'local_preview',origin:'http://127.0.0.1:8068',preview:true};
 assert.equal(validConfig(preview,preview.origin),true);
 for(const origin of ['https://qshair.com.ua','http://outside.test:8068','http://127.0.0.1.evil.test:8068'])assert.equal(validConfig({...preview,origin},origin),false);
 assert.equal(validConfig({...preview,preview:false},preview.origin),false);pass('preview transport is explicit and loopback-only');
 for(const raw of ['not-json',JSON.stringify({version:1,analytics:true,ads:false,at:Date.now()-181*86400000}),JSON.stringify({version:1,analytics:'yes',ads:false,at:Date.now()})]){
  const store=memory();store.setItem('qs-consent-v1',raw);assert.equal(setup(config,store).loads.length,0);
 }pass('expired/corrupt consent never activates collection');
 let x=setup();assert.equal(x.loads.length,0);x.core.engagement('phone','contact');await x.core.confirmedDelivery(confirmed);assert.equal(x.events.length,0);
 x.core.choose(true);assert.equal(x.loads.length,1);assert.equal(await x.core.confirmedDelivery(confirmed),false);pass('no consent has zero tags/events; no retrospective lead after grant');
 x=setup();x.core.choose(true);x.core.choose(true);assert.equal(x.loads.length,1);
 for(const status of ['accepted','pending','unknown','failed','not_found'])assert.equal(await x.core.confirmedDelivery({...confirmed,status}),false);
 assert.equal(await x.core.confirmedDelivery({...confirmed,httpStatus:202}),false);assert.equal(await x.core.confirmedDelivery({...confirmed,type:'review'}),false);assert.equal(await x.core.confirmedDelivery({...confirmed,receiptId:''}),false);
 await Promise.all([x.core.confirmedDelivery(confirmed),x.core.confirmedDelivery(confirmed)]);assert.equal(x.events.filter(e=>e.name==='generate_lead').length,1);
 let restored=setup(config,x.storage,x.session);await restored.core.confirmedDelivery(confirmed);assert.equal(restored.events.filter(e=>e.name==='generate_lead').length,0);pass('confirmed delivery only; concurrent/repeated/status/reload deduplication');
 x.core.engagement('phone','contact');x.core.engagement('calculator','calculator');x.core.engagement('calculator','calculator');x.core.engagement('callback','hero');
 assert.equal(x.events.filter(e=>e.name==='calculator_use').length,1);assert.equal(x.core.engagement('https://user@example.test/?phone=123','contact'),false);
 const encoded=JSON.stringify(x.events);for(const forbidden of [uuid,'receipt','phone=','value','currency','user_data'])assert.equal(encoded.includes(forbidden),false);
 x.core.choose(false);assert.equal(x.stops.length,1);const count=x.events.length;x.core.engagement('phone','contact');await x.core.confirmedDelivery({...confirmed,requestId:'abcdefab-1234-4234-8234-123456789abc'});assert.equal(x.events.length,count);pass('fixed anonymous engagement parameters; revoke stops later collection');
 const broken={getItem:()=>null,setItem:()=>{throw Error('denied');}};x=setup(config,broken);assert.equal(x.core.choose(true),false);assert.equal(x.loads.length,0);
 x=setup(config,memory(),broken);x.core.choose(true);assert.equal(await x.core.confirmedDelivery(confirmed),false);pass('consent/dedup storage failure suppresses collection/lead');
 x=setup();x.core.choose(true);x.storage.setItem=()=>{throw Error('now read-only');};assert.equal(x.core.choose(false),false);assert.equal(x.core.state().loaded,false);assert.equal(x.stops.length,1);assert.equal(setup(config,x.storage,x.session).loads.length,0);pass('revocation during storage failure stops current page and fails closed on reload');
 x=setup({...config,measurement:{...config.measurement,ads_import_approved:true}});x.core.choose(true,true);assert.equal(x.loads[0].ads,true);pass('separate advertising approval and explicit category consent');

 // Execute the real forms.js restoration/status path with a mocked backend;
 // no HTTP/network/form submission and no replacement of product reconcile code.
 async function formStatus(reply,status=200,repetitions=1){
  const x=setup();x.core.choose(true);x.session.setItem('qc-form-callback',uuid);
  const node=()=>({textContent:'send',hidden:false,disabled:false,addEventListener(name,f){this[name]=f;},click(){return this.clickHandler?.();}});
  const fieldset=node(),out=node(),check=node(),fresh=node(),submit=node();
  check.addEventListener=(n,f)=>{if(n==='click')check.clickHandler=f;};
  const nodes={fieldset,'.form-status':out,'.form-check':check,'.form-new':fresh,'[type=submit]':submit};
  const form={dataset:{kind:'callback'},querySelector:s=>nodes[s]??null,querySelectorAll:()=>[],addEventListener(){},setAttribute(){},removeAttribute(){}};
  const sandbox={window:{qsMeasurement:{confirmedDelivery:x.core.confirmedDelivery}},document:{querySelectorAll:()=>[form],getElementById:()=>null},sessionStorage:x.session,AbortController,setTimeout,clearTimeout,fetch:async()=>({status,json:async()=>reply})};
  vm.runInNewContext(fs.readFileSync(require.resolve('../site/forms.js'),'utf8'),sandbox);
  const settle=async()=>{for(let i=0;i<12;i++)await Promise.resolve();};await settle();
  for(let i=1;i<repetitions;i++){check.click();await settle();}
  return x.events.filter(e=>e.name==='generate_lead').length;
 }
 const server={request_id:uuid,type:'callback',status:'delivered',receipt_id:'synthetic-local-receipt'};
 assert.equal(await formStatus(server,200,3),1);
 for(const status of ['accepted','pending','unknown','failed'])assert.equal(await formStatus({...server,status}),0);
 assert.equal(await formStatus({...server,request_id:'different'}),0);assert.equal(await formStatus({...server,receipt_id:''}),0);assert.equal(await formStatus(server,202),0);
 pass('real forms.js mocked status integration: correlated delivered only, no click/HTTP200/unknown false lead');
 console.log(JSON.stringify({tier:'UNIT/MOCKED no Google/network/submission',results},null,2));
})().catch(e=>{console.error(e);process.exitCode=1;});
