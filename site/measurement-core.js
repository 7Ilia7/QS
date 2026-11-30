/* No browser/network dependencies: fixed event vocabulary and fail-closed consent. */
(function(root,factory){if(typeof module==='object'&&module.exports)module.exports=factory();else root.QSMeasurementCore=factory();})(typeof window==='object'?window:this,function(){
  'use strict';
  const consentKey='qs-consent-v1', leadKey='qs-measured-leads-v1';
  function validConfig(c,origin){
    const production=c?.mode==='production'&&/^https:\/\/[a-z0-9.-]+\.[a-z]{2,}$/.test(origin)&&!origin.endsWith('.sslip.io');
    const preview=c?.mode==='local_preview'&&c.preview===true&&/^http:\/\/(?:127\.0\.0\.1|localhost):\d{1,5}$/.test(origin);
    return Boolean(c?.schema===2&&(production||preview)&&c.origin===origin&&c.measurement?.enabled===true&&c.measurement.enhanced_measurement_disabled===true&&/^G-[A-Z0-9]{6,16}$/.test(c.measurement.ga4_id||''));
  }
  function create({config,origin,storage,session,hash,load,send,stop,now=Date.now}){
    const ready=validConfig(config,origin), pending=new Set();
    let consent={analytics:false,ads:false},chosen=false,loaded=false,calculated=false;
    try{const raw=storage.getItem(consentKey),c=JSON.parse(raw);if(c?.version===1&&typeof c.analytics==='boolean'&&typeof c.ads==='boolean'&&Number.isFinite(c.at)&&now()-c.at>=0&&now()-c.at<180*86400000){storage.setItem(consentKey,raw);if(storage.getItem(consentKey)!==raw)throw Error('storage');consent={analytics:c.analytics,ads:c.analytics&&c.ads};chosen=true;}}catch{}
    const allowed=()=>ready&&consent.analytics;
    const emit=(event,params)=>{if(!allowed()||!loaded)return false;send(event,params);return true;};
    function start(){if(!allowed()||loaded)return;loaded=true;load({analytics:true,ads:consent.ads&&config.measurement.ads_import_approved===true});emit('page_view',{});}
    function choose(analytics,ads=false){
      const next={analytics:ready&&analytics===true,ads:ready&&analytics===true&&ads===true&&config.measurement.ads_import_approved===true};
      try{const value=JSON.stringify({version:1,...next,at:now()});storage.setItem(consentKey,value);if(storage.getItem(consentKey)!==value)throw Error('storage');}catch{consent={analytics:false,ads:false};chosen=false;if(loaded){loaded=false;stop({reload:false});}return false;}
      const revoked=loaded&&(consent.analytics!==next.analytics||consent.ads!==next.ads);
      consent=next;chosen=true;
      if(revoked){loaded=false;stop({reload:true});}else start();
      return true;
    }
    function engagement(kind,placement){
      if(!['header','hero','contact','calculator','mobile','footer','portfolio','other'].includes(placement))return false;
      if(kind==='calculator'){if(calculated)return false;const sent=emit('calculator_use',{});if(sent)calculated=true;return sent;}
      if(!['callback','phone','whatsapp','instagram'].includes(kind))return false;
      return emit('booking_click',{booking_channel:kind,placement});
    }
    async function confirmedDelivery({requestId,receiptId,type,status,httpStatus}={}){
      if(type!=='callback'||status!=='delivered'||httpStatus!==200||typeof receiptId!=='string'||!receiptId.trim()||receiptId.length>512||!/^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(requestId||'')||pending.has(requestId))return false;
      pending.add(requestId);
      const eligible=allowed()&&loaded;
      try{
        const fingerprint=await hash(requestId);
        if(!/^[a-f0-9]{64}$/.test(fingerprint))return false;
        const raw=session.getItem(leadKey),seen=raw?JSON.parse(raw):[];
        if(!Array.isArray(seen)||seen.length>=256||seen.some(x=>typeof x!=='string'||!/^[a-f0-9]{64}$/.test(x))||seen.includes(fingerprint))return false;
        const value=JSON.stringify([...seen,fingerprint]);session.setItem(leadKey,value);
        if(session.getItem(leadKey)!==value)return false;
        return eligible&&emit('generate_lead',{lead_source:'callback'});
      }catch{return false;}finally{pending.delete(requestId);}
    }
    start();
    return {choose,engagement,confirmedDelivery,state:()=>({ready,chosen,loaded,analytics:consent.analytics,ads:consent.ads&&config?.measurement?.ads_import_approved===true})};
  }
  return {create,validConfig};
});
