'use strict';
// The single Google integration is gtag.js -> GA4. Ads uses a future approved
// GA4 import, never a second AW conversion tag or enhanced/customer-data upload.
(() => {
  const config=window.QS_SITE_CONFIG, id=config?.measurement?.ga4_id;
  const localPreview=config?.mode==='local_preview'&&config.preview===true&&/^http:\/\/(?:127\.0\.0\.1|localhost):\d{1,5}$/.test(location.origin)&&config.origin===location.origin;
  function previewEvent(kind,detail){if(localPreview)window.dispatchEvent(new CustomEvent('qs:local-measurement',{detail:{kind,...detail}}));}
  let tag=null, opener=null;
  const safePage=location.origin+(['/','/index.html','/privacy.html'].includes(location.pathname)?location.pathname:'/');
  const memory=()=>({getItem:()=>null,setItem:()=>{throw Error('storage unavailable');}});
  let storage,session;try{storage=localStorage;}catch{storage=memory();}try{session=sessionStorage;}catch{session=memory();}
  function stop({reload=true}={}){
    if(id)window['ga-disable-'+id]=true;
    tag?.remove();window.dataLayer=[];window.gtag=()=>{};
    const hosts=location.hostname.split('.');
    for(const part of document.cookie.split(';')){
      const name=part.trim().split('=')[0];if(!/^_ga(?:_|$)|^_gcl_|^_gac_/.test(name))continue;
      document.cookie=name+'=; Max-Age=0; path=/';
      for(let i=0;i<hosts.length-1;i++)document.cookie=name+'=; Max-Age=0; path=/; domain=.'+hosts.slice(i).join('.');
    }
    // Already transmitted/in-flight data cannot be recalled. Reload removes the
    // loaded library; denied consent is persisted before this call.
    if(reload)location.reload();
  }
  function load(consent){
    window['ga-disable-'+id]=false;
    window.dataLayer=[];window.gtag=function(){window.dataLayer.push(arguments);};
    window.gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    window.gtag('set','ads_data_redaction',true);window.gtag('set','url_passthrough',false);
    window.gtag('consent','update',{analytics_storage:'granted',ad_storage:consent.ads?'granted':'denied',ad_user_data:consent.ads?'granted':'denied',ad_personalization:'denied'});
    window.gtag('set','send_page_view',false);window.gtag('js',new Date());
    window.gtag('config',id,{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,page_location:safePage,page_referrer:'',ignore_referrer:true});
    if(localPreview){previewEvent('tag_mock',{measurement_id:id});return;}
    tag=document.createElement('script');tag.async=true;tag.src='https://www.googletagmanager.com/gtag/js?id='+id;tag.referrerPolicy='no-referrer';document.head.append(tag);
  }
  const core=window.QSMeasurementCore.create({config,origin:location.origin,storage,session,load,stop,
    hash:async value=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(value)))].map(x=>x.toString(16).padStart(2,'0')).join(''),
    send:(event,params)=>{const payload={...params,send_to:id,page_location:safePage,page_referrer:''};window.gtag?.('event',event,payload);previewEvent('event_mock',{event,params:payload});}});
  window.qsMeasurement={confirmedDelivery:core.confirmedDelivery};
  const dialog=document.createElement('dialog');dialog.className='consent-panel';dialog.setAttribute('aria-labelledby','consent-title');
  dialog.innerHTML=`<div class="consent-header"><h2 id="consent-title">Ваш вибір приватності</h2><button type="button" class="consent-close" data-choice="close" aria-label="Закрити налаштування приватності"><span aria-hidden="true">×</span></button></div><div class="consent-body"><p class="consent-intro">Сайт, калькулятор і заявка доступні без аналітики.</p><label class="consent-choice"><span><strong>Аналітика Google</strong><span id="consent-analytics-hint">Перегляди та взаємодія із сайтом.</span></span><input id="consent-analytics" type="checkbox" role="switch" aria-describedby="consent-analytics-hint"></label><label class="consent-choice" ${config?.measurement?.ads_import_approved===true?'':'hidden'}><span><strong>Результати реклами Google</strong></span><input id="consent-ads" type="checkbox" role="switch"></label><p id="consent-availability"></p><details class="consent-details"><summary>Про дані та згоду</summary><p>Імена, телефони й текст заявки не надсилаємо в аналітику. Розрахунок не є оплатою. Уже надіслані дані не видаляються після відкликання згоди.</p><a href="privacy.html">Політика конфіденційності <span aria-hidden="true">↗</span></a></details><p class="consent-feedback" role="status"></p></div><div class="consent-actions"><button type="button" data-choice="deny">Лише необхідні</button><button type="button" data-choice="save">Зберегти вибір</button></div>`;
  document.body.append(dialog);
  const analytics=dialog.querySelector('#consent-analytics'),ads=dialog.querySelector('#consent-ads');
  const button=document.createElement('button');button.type='button';button.className='privacy-settings text-link';button.textContent='Налаштування приватності';
  (document.querySelector('.footer__inner')||document.body).append(button);
  function open(){
    opener=document.activeElement;const state=core.state();analytics.checked=state.analytics;ads.checked=state.ads;analytics.disabled=!state.ready;ads.disabled=!state.ready||!config.measurement.ads_import_approved||!analytics.checked;
    dialog.querySelector('#consent-availability').textContent=state.ready?'Змінити або відкликати згоду можна в налаштуваннях приватності внизу сайту.':'Необов’язкова аналітика та реклама зараз вимкнені.';
    dialog.showModal();document.body.classList.add('consent-open');dialog.querySelector('[data-choice=deny]').focus();
  }
  analytics.addEventListener('change',()=>{ads.disabled=!analytics.checked||!config.measurement.ads_import_approved;if(ads.disabled)ads.checked=false;});
  button.addEventListener('click',open);
  dialog.addEventListener('close',()=>{document.body.classList.remove('consent-open');opener?.focus({preventScroll:true});});
  // Keep keyboard navigation inside the decision, including embedded previews.
  dialog.addEventListener('keydown',event=>{
    if(event.key!=='Tab')return;
    const controls=[...dialog.querySelectorAll('button:not([disabled]),input:not([disabled]),summary,a[href]')].filter(node=>node.getClientRects().length);
    const first=controls[0],last=controls[controls.length-1];
    if(event.shiftKey&&document.activeElement===first){event.preventDefault();last.focus();}
    else if(!event.shiftKey&&document.activeElement===last){event.preventDefault();first.focus();}
  });
  dialog.querySelectorAll('[data-choice]').forEach(b=>b.addEventListener('click',()=>{
    if(b.dataset.choice==='close'){dialog.close();return;}
    if(!core.choose(b.dataset.choice==='save'&&analytics.checked,b.dataset.choice==='save'&&ads.checked)){
      dialog.querySelector('.consent-feedback').textContent='Збір на цій сторінці вимкнено, але зберегти вибір не вдалося. Перевірте налаштування сховища браузера.';return;
    }
    dialog.close();
  }));
  if(core.state().ready&&!core.state().chosen)open();
  window.addEventListener('storage',e=>{if(e.key==='qs-consent-v1')location.reload();});
  document.addEventListener('click',event=>{
    const target=event.target.closest('a,button');if(!target)return;
    let kind=null;const href=target.getAttribute('href')||'';
    if(href.startsWith('tel:'))kind='phone';
    else if(href.startsWith('https://wa.me/'))kind='whatsapp';
    else if(href.startsWith('https://www.instagram.com/'))kind='instagram';
    else if(target.matches('[data-open-callback],#calc-booking')||href==='#contact'||href==='#callback-form')kind='callback';
    if(!kind)return;
    const placement=target.id==='mobile-booking'?'mobile':target.closest('header')?'header':target.closest('footer')?'footer':target.closest('section')?.id||'other';
    core.engagement(kind,placement);
  });
  document.querySelector('#calcForm')?.addEventListener('change',()=>core.engagement('calculator','calculator'));
  // Maps uses separate, per-page external-content permission, not analytics consent.
  const map=document.querySelector('#map-container iframe'),placeholder=document.querySelector('.map-placeholder'),mapOff=document.querySelector('#map-deny');
  document.querySelector('#map-allow')?.addEventListener('click',()=>{
    if(localPreview){previewEvent('map_blocked_local_preview',{});return;}
    const source=map?.dataset.src;
    if(!source?.startsWith('https://www.google.com/maps/embed?'))return;
    map.src=source;map.hidden=false;placeholder.hidden=true;mapOff.hidden=false;
  });
  mapOff?.addEventListener('click',()=>{map.removeAttribute('src');map.hidden=true;placeholder.hidden=false;mapOff.hidden=true;document.querySelector('#map-allow').focus();});
})();
