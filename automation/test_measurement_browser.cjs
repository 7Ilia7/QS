// Execute the actual browser adapter in a tiny inert DOM. Tag nodes and gtag
// commands are captured locally; no browser automation or external request.
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),crypto=require('node:crypto');
const Core=require('../site/measurement-core.js');
function environment(enabled=false,preview=false){
 const config={schema:2,mode:'production',origin:'https://quality.test',measurement:{enabled,ga4_id:'G-TEST1234',enhanced_measurement_disabled:true,ads_import_approved:false}};
 if(preview)Object.assign(config,{mode:'local_preview',origin:'http://127.0.0.1:8068',preview:true});
 const values=new Map();const storage={getItem:k=>values.get(k)||null,setItem:(k,v)=>values.set(k,String(v))};
 let loads=0,reloads=0;const tags=[],tagCommandSnapshots=[];
 const n=()=>({classList:{add(){},remove(){}},addEventListener(name,fn){this[name]=fn;},setAttribute(){},append(){},focus(){},showModal(){},close(){this.closeHandler?.();},remove(){this.removed=true;}});
 const analytics=n(),ads=n(),availability=n(),feedback=n(),deny=n(),save=n(),close=n(),link=n();
 deny.dataset={choice:'deny'};save.dataset={choice:'save'};close.dataset={choice:'close'};
 const dialog=n();dialog.querySelector=s=>({'#consent-analytics':analytics,'#consent-ads':ads,'#consent-availability':availability,'.consent-feedback':feedback,'[data-choice=deny]':deny}[s]);dialog.querySelectorAll=()=>[deny,save,close];
 dialog.addEventListener=(name,fn)=>{if(name==='close')dialog.closeHandler=fn;};
 const footer=n(),doc={cookie:'',activeElement:n(),body:n(),head:{append(tag){loads++;tags.push(tag);tagCommandSnapshots.push(window.dataLayer.map(a=>Array.from(a)));}},createElement:tag=>tag==='dialog'?dialog:n(),querySelector:s=>s==='.footer__inner'?footer:null,addEventListener(){}};
 const previewEvents=[];const window={QS_SITE_CONFIG:config,QSMeasurementCore:Core,addEventListener(){},dispatchEvent:event=>previewEvents.push(event.detail)};
 const sandbox={window,document:doc,location:{origin:config.origin,hostname:preview?'127.0.0.1':'quality.test',pathname:'/index.html',search:'?phone=secret&gclid=synthetic-click',hash:'#name=private',reload(){reloads++;}},localStorage:storage,sessionStorage:storage,crypto:crypto.webcrypto,TextEncoder,Uint8Array,Date,CustomEvent:class{constructor(type,{detail}){this.type=type;this.detail=detail;}}};
 vm.runInNewContext(fs.readFileSync(require.resolve('../site/measurement.js'),'utf8'),sandbox);
 return {window,analytics,deny,save,storage,tags,tagCommandSnapshots,previewEvents,loads:()=>loads,reloads:()=>reloads};
}
(async()=>{
 let x=environment();x.analytics.checked=true;x.save.click();assert.equal(x.loads(),0);assert.equal(x.window.gtag,undefined);
 x=environment(true);assert.equal(x.loads(),0);x.analytics.checked=true;x.save.click();assert.equal(x.loads(),1);
 const commands=()=>x.window.dataLayer.map(a=>Array.from(a));
 const globalView=commands().map((a,i)=>({a,i})).filter(({a})=>a[0]==='set'&&a[1]==='send_page_view');
 assert.equal(globalView.length,1,'one global automatic-view suppression is required');assert.equal(globalView[0].a[2],false);
 assert.ok(globalView[0].i<commands().findIndex(a=>a[0]==='js'),'global false precedes js initialization');
 assert.ok(globalView[0].i<commands().findIndex(a=>a[0]==='config'),'global false precedes config');
 assert.ok(x.tagCommandSnapshots[0].some(a=>a[0]==='set'&&a[1]==='send_page_view'&&a[2]===false),'global false queued before script insertion');
 assert.equal(commands().filter(a=>a[0]==='event'&&a[1]==='page_view').length,1,'keep one explicit sanitized page view');
 assert.deepEqual(JSON.parse(JSON.stringify(commands()[0])),['consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}]);
 assert.equal(commands().filter(a=>a[0]==='config').length,1);assert.equal(x.tags[0].src,'https://www.googletagmanager.com/gtag/js?id=G-TEST1234');
 const config=commands().find(a=>a[0]==='config')[2];assert.equal(config.send_page_view,false);assert.equal(config.page_location,'https://quality.test/index.html');assert.equal(config.page_referrer,'');
 const body={requestId:'12345678-1234-4234-8234-123456789abc',receiptId:'local-synthetic-receipt',type:'callback',status:'delivered',httpStatus:200};
 await x.window.qsMeasurement.confirmedDelivery(body);await x.window.qsMeasurement.confirmedDelivery(body);
 assert.equal(commands().filter(a=>a[1]==='generate_lead').length,1);const serialized=JSON.stringify(commands());assert.equal(serialized.includes('secret'),false);assert.equal(serialized.includes('private'),false);assert.equal(serialized.includes(body.requestId),false);assert.equal(serialized.includes(body.receiptId),false);
 x.deny.click();assert.equal(x.window['ga-disable-G-TEST1234'],true);assert.equal(x.tags[0].removed,true);assert.equal(x.reloads(),1);
 x=environment(true,true);x.analytics.checked=true;x.save.click();assert.equal(x.loads(),0);assert.equal(x.previewEvents.filter(e=>e.kind==='tag_mock').length,1);
 const previewCommands=x.window.dataLayer.map(a=>Array.from(a));assert.ok(previewCommands.findIndex(a=>a[0]==='set'&&a[1]==='send_page_view'&&a[2]===false)<previewCommands.findIndex(a=>a[0]==='js'));assert.equal(x.previewEvents.filter(e=>e.event==='page_view').length,1);
 await x.window.qsMeasurement.confirmedDelivery(body);await x.window.qsMeasurement.confirmedDelivery(body);assert.equal(x.previewEvents.filter(e=>e.event==='generate_lead').length,1);assert.equal(JSON.stringify(x.previewEvents).includes(body.requestId),false);
 console.log(JSON.stringify({tier:'UNIT/MOCKED actual measurement.js inert tag sink, no Google hits',result:'PASS',scenarios:['disabled prevents tag','consent commands precede one tag','global send_page_view false once before js/config/script; one explicit view retained','one config/no automatic pageview','sanitized page/referrer and no customer IDs','one confirmed lead','revoke disables/removes tag then reloads','loopback owner preview has no Google script and deduplicated local lead']},null,2));
})().catch(e=>{console.error(e);process.exitCode=1;});
