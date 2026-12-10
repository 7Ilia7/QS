'use strict';
// A new root visit starts at the introduction. Hashes, reload and history retain
// native browser restoration; never reset scroll after user interaction.
let interactedBeforeLoad = false;
['pointerdown', 'wheel', 'touchmove', 'keydown'].forEach(type => {
  window.addEventListener(type, () => { interactedBeforeLoad = true; }, {once: true, passive: true});
});
window.addEventListener('pageshow', event => {
  const navigation = performance.getEntriesByType('navigation')[0];
  if (!event.persisted && !interactedBeforeLoad && navigation?.type === 'navigate' && !location.hash) {
    window.scrollTo({top: 0, left: 0, behavior: 'instant'});
  }
}, {once: true});
// Booking is a conversation with the studio, not an automatic API submission.
document.documentElement.classList.add('js');
const menuButton = document.getElementById('hamburger');
const nav = document.getElementById('nav');
const overlay = document.getElementById('mobile-overlay');
const mobile = window.matchMedia('(max-width: 760px)');
function setMenu(open, restoreFocus = false) {
  if (!nav || !menuButton) return;
  const expanded = Boolean(open && mobile.matches);
  nav.classList.toggle('open', expanded);
  nav.inert = mobile.matches && !expanded;
  menuButton.setAttribute('aria-expanded', String(expanded));
  menuButton.setAttribute('aria-label', expanded ? 'Закрити меню' : 'Відкрити меню');
  document.body.classList.toggle('menu-open', expanded);
  if (overlay) overlay.hidden = !expanded;
  if (restoreFocus) menuButton.focus();
}
menuButton?.addEventListener('click', () => setMenu(menuButton.getAttribute('aria-expanded') !== 'true'));
overlay?.addEventListener('click', () => setMenu(false, true));
nav?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => setMenu(false)));
mobile.addEventListener('change', () => setMenu(false));
setMenu(false);
document.addEventListener('keydown', event => {
  if (menuButton?.getAttribute('aria-expanded') !== 'true') return;
  if (event.key === 'Escape') { setMenu(false, true); return; }
  if (event.key !== 'Tab') return;
  const controls = [menuButton, ...nav.querySelectorAll('a')];
  const index = controls.indexOf(document.activeElement);
  event.preventDefault();
  const next = index < 0 ? 0 : (index + (event.shiftKey ? -1 : 1) + controls.length) % controls.length;
  controls[next].focus();
});

// Manual result gallery: photo controls are siblings of the price disclosure.
function createServiceWorkGallery(priceButton, slides) {
  const tile = document.createElement('article');
  tile.className = 'service-card service-card-0 service-work-gallery';tile.id = 'service-work-gallery';
  const frame = document.createElement('div');frame.className = 'service-work-frame';
  frame.setAttribute('role', 'group');frame.setAttribute('aria-label', 'Роботи з нарощування — 5 фотографій');
  const image = priceButton.querySelector('img');image.draggable = false;
  priceButton.querySelector('.noir-service-overlay')?.remove();
  const previous = document.createElement('button'), next = document.createElement('button');
  previous.type = next.type = 'button';previous.className = 'service-work-prev';next.className = 'service-work-next';
  previous.setAttribute('aria-label', 'Попередня робота з нарощування');next.setAttribute('aria-label', 'Наступна робота з нарощування');
  previous.textContent = '‹';next.textContent = '›';
  const counter = document.createElement('span');counter.className = 'service-work-counter';counter.setAttribute('aria-live', 'polite');counter.setAttribute('aria-atomic', 'true');
  let index = 0;
  function show(value) {
    index = (value + slides.length) % slides.length;
    for (const attr of ['srcset', 'sizes', 'width', 'height', 'src', 'alt']) image.setAttribute(attr, slides[index].getAttribute(attr));
    counter.textContent = (index + 1) + ' / ' + slides.length;
    frame.dataset.slide = String(index);
  }
  previous.addEventListener('click', () => show(index - 1));next.addEventListener('click', () => show(index + 1));
  frame.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();if (!event.repeat) show(index + (event.key === 'ArrowRight' ? 1 : -1));
  });
  let gesture = null;
  frame.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.pointerType !== 'touch' || event.target.closest('button')) return;
    gesture = {id:event.pointerId, x:event.clientX, y:event.clientY};
    frame.setPointerCapture(event.pointerId);
  });
  frame.addEventListener('pointerup', event => {
    if (!gesture || gesture.id !== event.pointerId) return;
    const dx = event.clientX - gesture.x, dy = event.clientY - gesture.y;
    gesture = null;
    if (Math.abs(dx) >= Math.max(35, Math.min(60, frame.clientWidth * .12)) && Math.abs(dx) > Math.abs(dy) * 1.35) show(index + (dx < 0 ? 1 : -1));
  });
  frame.addEventListener('pointercancel', () => { gesture = null; });
  priceButton.className = 'service-work-price';
  frame.append(image, previous, next, counter);tile.append(frame, priceButton);show(0);
  return tile;
}

// Services: native details fallback, enhanced stable photo grid and full-width price.
function setupServiceMosaic() {
  const grid = document.getElementById('pricing'), host = document.getElementById('service-price-panels');
  if (!grid || !host) return;
  const sources = [...grid.querySelectorAll(':scope > details')];
  if (sources.length !== 5 || sources.some(card => !card.querySelector('summary'))) return;
  const template = document.getElementById('service-work-slides');
  const slides = template ? [...template.content.querySelectorAll('img')] : [];
  if (slides.length !== 5) return;
  let active = null;
  const motion = () => matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth';
  function closePrices(restoreFocus = false) {
    if (!active) return;
    const previous = active;
    previous.panel.hidden = true;
    previous.button.setAttribute('aria-expanded', 'false');
    active = null;
    if (restoreFocus) {
      previous.button.focus({preventScroll: true});
      previous.button.scrollIntoView({behavior: motion(), block: 'nearest'});
    }
  }
  const entries = sources.map((source, index) => {
    const summary = source.querySelector('summary');
    const title = [...summary.querySelector('.noir-service-title').childNodes].filter(node => node.nodeType === Node.TEXT_NODE).map(node => node.textContent).join('').trim();
    const button = document.createElement('button');
    button.type = 'button';button.className = 'service-card service-card-' + index;button.id = 'service-card-' + index;
    button.setAttribute('aria-expanded', 'false');button.setAttribute('aria-controls', 'service-price-' + index);button.setAttribute('aria-label', title + ' — прайс');
    button.append(...summary.childNodes);
    const panel = document.createElement('section');
    panel.className = 'service-price-panel';panel.id = 'service-price-' + index;panel.hidden = true;
    panel.setAttribute('role', 'region');panel.setAttribute('aria-labelledby', 'service-price-title-' + index);
    const header = document.createElement('div');header.className = 'service-price-header';
    const heading = document.createElement('h3');heading.id = 'service-price-title-' + index;heading.textContent = title;heading.tabIndex = -1;
    const close = document.createElement('button');close.type = 'button';close.className = 'service-price-close';close.textContent = 'Закрити ×';close.setAttribute('aria-label', 'Закрити прайс: ' + title);
    header.append(heading, close);panel.append(header, ...[...source.childNodes].filter(node => node !== summary));
    const entry = {button, panel, heading};
    button.addEventListener('click', () => {
      if (active === entry) { closePrices(true); return; }
      closePrices();active = entry;panel.hidden = false;button.setAttribute('aria-expanded', 'true');
      heading.focus({preventScroll: true});panel.scrollIntoView({behavior: motion(), block: 'start'});
    });
    close.addEventListener('click', () => closePrices(true));
    panel.addEventListener('keydown', event => {if (event.key === 'Escape') {event.preventDefault();closePrices(true);}});
    entry.tile = index === 0 ? createServiceWorkGallery(button, slides) : button;
    return entry;
  });
  grid.replaceChildren(...entries.map(entry => entry.tile));host.replaceChildren(...entries.map(entry => entry.panel));grid.classList.add('is-enhanced');
}
setupServiceMosaic();

// Work-only estimate is a live draft; the backend derives its own monetary totals.
const calc = document.getElementById('calcForm');
const grams = document.getElementById('calc-grams');
const master = document.getElementById('calc-master');
const removal = document.getElementById('calc-removal');
const money = value => new Intl.NumberFormat('uk-UA').format(value) + ' ₴';
const workRates = {master: [3100, 5300, 7500, 9700], olena: [4400, 6600, 8800, 11000]};
const rangeLabels = ['Менше 50 г', 'Від 50 до менш ніж 100 г', 'Від 100 до менш ніж 200 г', 'Від 200 г'];
let currentEstimate = null;
window.qsCalculation = {get: () => currentEstimate ? {...currentEstimate} : null};
function updateEstimate() {
  if (!calc) return;
  const weight = grams.valueAsNumber, rates = workRates[master.value];
  const valid = grams.value.trim() !== '' && Number.isFinite(weight) && weight > 0 && rates;
  const whatsapp = document.getElementById('whatsapp-booking');
  currentEstimate = null;
  const values = {master: master.selectedOptions[0]?.textContent || '—', weight: '—', range: '—', work: '—', removal: '—'};
  if (!valid) {
    grams.setAttribute('aria-invalid', 'true');
    document.getElementById('calc-price').textContent = '—';
    document.getElementById('calc-breakdown').textContent = 'Введіть додатну вагу волосся в грамах.';
    document.getElementById('calc-explanation').textContent = 'Введіть додатну вагу для розрахунку. Волосся оплачується окремо.';
    if (whatsapp) whatsapp.href = 'https://wa.me/380985601157?text=' + encodeURIComponent('Добрий день! Хочу консультацію щодо нарощування. Допоможіть підібрати вагу волосся та майстра.');
  } else {
    grams.removeAttribute('aria-invalid');
    const bracket = weight < 50 ? 0 : weight < 100 ? 1 : weight < 200 ? 2 : 3;
    const work = rates[bracket], extra = removal.checked ? 1300 : 0, total = work + extra;
    currentEstimate = {version:1, master:master.value, grams:weight, removal:removal.checked, masterLabel:values.master, range:rangeLabels[bracket], work, extra, total};
    Object.assign(values,{weight:String(weight).replace('.',',')+' г',range:rangeLabels[bracket],work:money(work),removal:extra?money(extra):'Не додано'});
    document.getElementById('calc-price').textContent = money(total);
    document.getElementById('calc-breakdown').textContent = 'Робота: ' + money(work) + '; зняття: ' + money(extra) + '; разом: ' + money(total);
    document.getElementById('calc-explanation').textContent = 'Волосся оплачується окремо. Остаточний підбір узгоджуємо на консультації.';
    if (whatsapp) whatsapp.href = 'https://wa.me/380985601157?text=' + encodeURIComponent('Добрий день! Хочу консультацію щодо нарощування: '+weight+' г, '+values.master+'. Робота: '+money(work)+', зняття: '+money(extra)+', разом за роботу: '+money(total)+', без вартості волосся.');
  }
  for (const [key,value] of Object.entries(values)) document.getElementById('estimate-'+key).textContent = value;
  document.getElementById('calc-booking').disabled = !currentEstimate;
  document.dispatchEvent(new CustomEvent('qs:estimate-change'));
}
calc?.addEventListener('input', updateEstimate);
calc?.addEventListener('change', updateEstimate);
calc?.addEventListener('submit', event => event.preventDefault());
calc?.addEventListener('reset', () => requestAnimationFrame(updateEstimate));
document.getElementById('calc-booking')?.addEventListener('click', () => openCallback(true));
updateEstimate();

// Start metadata requests on page load; playback remains a native user action.
document.querySelectorAll('.video-grid video').forEach((video,index) => {
  // Reserve the same CSS frame, but prepare offscreen media only near its row.
  if ('IntersectionObserver' in window) {
    const prepare = new IntersectionObserver(entries => {
      if (!entries.some(entry => entry.isIntersecting)) return;
      video.preload = 'metadata'; video.load(); prepare.disconnect();
    }, {rootMargin:'600px 0px'});
    prepare.observe(video);
  } else { video.preload = 'metadata'; video.load(); }
  const source = video.querySelector('source');
  const retry = document.createElement('button');
  retry.className = 'video-retry text-link';
  retry.type = 'button';
  retry.textContent = 'Повторити завантаження';
  retry.hidden = true;
  const status = document.createElement('p');
  status.className = 'video-status';
  status.id = 'video-status-' + index;
  status.setAttribute('role','status');
  status.setAttribute('aria-live','polite');
  video.after(retry,status);
  retry.setAttribute('aria-describedby',status.id);
  video.setAttribute('aria-describedby',status.id);
  function failed() {
    status.textContent = 'Не вдалося підготувати відео. Перевірте з’єднання та спробуйте ще раз.';
    retry.hidden = false;
    retry.disabled = false;
    video.dataset.mediaState = 'error';
  }
  function ready() {
    status.textContent = '';
    if (document.activeElement === retry) video.focus({preventScroll:true});
    retry.hidden = true;
    retry.disabled = false;
    video.dataset.mediaState = 'metadata-ready';
  }
  source.addEventListener('error',failed);
  video.addEventListener('error',failed);
  video.addEventListener('loadedmetadata',ready);
  video.addEventListener('canplay',ready);
  retry.addEventListener('click',() => {
    retry.disabled = true;
    status.textContent = 'Готуємо відео до перегляду…';
    video.load(); // retry preparation only; never initiate playback
  });
  if (video.error || video.networkState === 3) failed();
});

// Booking opens the existing callback without sending a request.
function openCallback(attach = false, phoneFocus = false) {
  const form = document.getElementById('callback-form');
  if (!form) return;
  document.dispatchEvent(new CustomEvent('qs:callback-open',{detail:{attach}}));
  const locked = form.querySelector('fieldset').disabled;
  const recovery = [...form.querySelectorAll('.form-check,.form-new')].find(el => !el.hidden);
  const target = locked ? (recovery || form.querySelector('.form-status')) : (phoneFocus ? document.getElementById('callback-phone') : document.getElementById('callback-title'));
  form.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'});
  target?.focus({preventScroll:true});
  scheduleBooking();
}
document.querySelectorAll('[data-open-callback]').forEach(link => link.addEventListener('click',event => {
  event.preventDefault(); openCallback(false,link.id === 'mobile-booking');
}));

// A compact mobile action yields space to prices, calculator, contact and keyboard.
const bookingBar = document.getElementById('mobile-booking');
let bookingFrame = 0;
function scheduleBooking() {
  if (bookingFrame) return;
  bookingFrame = requestAnimationFrame(() => {
    bookingFrame = 0;
    if (!bookingBar) return;
    const viewport = window.visualViewport;
    const keyboard = Boolean(document.activeElement?.matches('input,textarea,select,[contenteditable=true]')) || (viewport && innerHeight - viewport.height > 120);
    const overlaps = ['services','calculator','contact'].some(id => {
      const rect=document.getElementById(id)?.getBoundingClientRect();
      return rect && rect.top < innerHeight && rect.bottom > 0;
    }) || (() => {const r=document.querySelector('footer').getBoundingClientRect();return r.top < innerHeight;})();
    bookingBar.hidden = innerWidth > 760 || keyboard || overlaps || document.body.classList.contains('menu-open');
  });
}
['scroll','resize','focusin','focusout'].forEach(type => window.addEventListener(type,scheduleBooking,{passive:true}));
window.visualViewport?.addEventListener('resize',scheduleBooking);
scheduleBooking();

// Content slots use text nodes and local images, never HTML from supplied content.
const text = (value, max=600) => typeof value === 'string' ? value.trim().slice(0,max) : '';
const node = (tag, cls, value) => {const el=document.createElement(tag);if(cls)el.className=cls;if(value)el.textContent=value;return el;};
const validPhoto = photo => photo && /^img\/[a-zA-Z0-9/_-]+\.(webp|avif|jpe?g|png)$/.test(photo.src || '') && Number.isInteger(photo.width) && Number.isInteger(photo.height) && photo.width>0 && photo.height>0 && text(photo.alt);
function contentImage(photo) {
  const img=node('img');img.src=photo.src;img.alt=text(photo.alt,180);img.width=photo.width;img.height=photo.height;img.loading='lazy';img.decoding='async';return img;
}
function draftBadge(label='Матеріали очікуються') {return node('span','preview-badge',label);}
let disposeCases=()=>{};
function renderCases(entries) {
  disposeCases();
  const list=document.getElementById('case-list');list.replaceChildren();
  const cases=(Array.isArray(entries)&&entries.length?entries.slice(0,6):[{}]).map(item=>item&&typeof item==='object'?item:{});
  const paired=item=>item.status==='ready'&&validPhoto(item.before)&&validPhoto(item.after)&&item.before.width===item.after.width&&item.before.height===item.after.height;
  const dialog=node('dialog','case-view');dialog.id='case-view';dialog.setAttribute('aria-labelledby','case-view-title');dialog.setAttribute('aria-describedby','case-view-help');
  const header=node('div','case-view-header'),title=node('h2','','Робота');title.id='case-view-title';
  const close=node('button','case-view-close','Закрити ×');close.type='button';close.autofocus=true;
  header.append(title,close);
  const body=node('div','case-view-body');
  const help=node('p','case-view-help','Рухайте межу, щоб порівняти фото до та після.');help.id='case-view-help';
  const footer=node('div','case-view-footer'),previous=node('button','case-view-nav','←'),next=node('button','case-view-nav','→'),counter=node('p','case-view-counter');
  previous.type=next.type='button';previous.setAttribute('aria-label','Попередня робота');next.setAttribute('aria-label','Наступна робота');
  counter.setAttribute('role','status');counter.setAttribute('aria-live','polite');footer.append(previous,counter,next);
  dialog.append(header,body,footer);document.body.append(dialog);
  let current=0,opener=null,savedScroll=null,disposeView=()=>{};

  function showWork(index) {
    disposeView();body.replaceChildren();current=index;
    const item=cases[index];title.textContent=text(item.title,120)||'Робота '+(index+1);counter.textContent=(index+1)+' / '+cases.length;
    previous.disabled=index===0;next.disabled=index===cases.length-1;
    if(document.activeElement===previous&&previous.disabled||document.activeElement===next&&next.disabled)close.focus({preventScroll:true});
    if(!paired(item)){body.append(node('p','comparison-error','Фото тимчасово недоступні. Оберіть іншу роботу.'));disposeView=()=>{};return;}
    const controller=new AbortController(),signal=controller.signal;
    let active=true,captured=null;
    const frame=node('div','comparison-frame');frame.dataset.paired='true';frame.style.setProperty('--comparison','50%');frame.setAttribute('aria-busy','true');
    const after=node('div','comparison-layer comparison-after'),before=node('div','comparison-layer comparison-before');
    const images=[contentImage(item.after),contentImage(item.before)];images.forEach(img=>{img.loading='eager';});
    after.append(images[0]);before.append(images[1]);
    frame.append(after,before,node('span','comparison-label comparison-label-before','ДО'),node('span','comparison-label comparison-label-after','ПІСЛЯ'));
    const divider=node('span','comparison-divider');divider.setAttribute('aria-hidden','true');divider.append(node('span','','↔'));frame.append(divider);
    const controls=node('div','case-view-controls'),label=node('label','comparison-control','Порівняння до та після — робота '+(index+1));
    const range=node('input');range.type='range';range.min='0';range.max='100';range.step='1';range.value='50';range.id='case-view-range';range.setAttribute('aria-valuetext','50% фото до');label.htmlFor=range.id;
    const output=node('output','comparison-value','50%');output.htmlFor=range.id;
    const status=node('p','case-view-status','Завантажуємо фото…');status.setAttribute('role','status');
    controls.append(label,output,range);body.append(frame,controls,status,help);
    function compare(value) {
      if(!active||range.disabled)return;
      const v=Math.max(0,Math.min(100,value));range.value=String(v);frame.style.setProperty('--comparison',v+'%');output.textContent=v+'%';range.setAttribute('aria-valuetext',v+'% фото до');
    }
    const move=event=>{const rect=frame.getBoundingClientRect();compare(Math.round((event.clientX-rect.left)/rect.width*100));};
    const release=()=>{if(captured!==null&&frame.hasPointerCapture(captured))frame.releasePointerCapture(captured);captured=null;};
    range.addEventListener('input',()=>compare(Number(range.value)),{signal});
    frame.addEventListener('pointerdown',event=>{if(event.button!==0||!active||range.disabled)return;captured=event.pointerId;frame.setPointerCapture(captured);move(event);},{signal});
    frame.addEventListener('pointermove',event=>{if(frame.hasPointerCapture(event.pointerId))move(event);},{signal});
    frame.addEventListener('pointerup',release,{signal});frame.addEventListener('pointercancel',release,{signal});
    const loaded=img=>new Promise((resolve,reject)=>{
      const cleanup=()=>{img.removeEventListener('load',check);img.removeEventListener('error',failed);signal.removeEventListener('abort',failed);};
      const check=()=>{cleanup();if(img.naturalWidth>0&&Math.abs(img.naturalWidth/img.naturalHeight-item.before.width/item.before.height)<=.001)resolve();else reject(Error('frame'));};
      const failed=()=>{cleanup();reject(Error('image'));};
      if(img.complete){check();return;}
      img.addEventListener('load',check,{once:true});img.addEventListener('error',failed,{once:true});signal.addEventListener('abort',failed,{once:true});
    });
    Promise.all(images.map(loaded)).then(()=>{if(active){status.textContent='';frame.setAttribute('aria-busy','false');}}).catch(()=>{
      if(!active)return;
      const rangeFocused=document.activeElement===range;
      range.disabled=true;release();frame.dataset.paired='false';frame.setAttribute('aria-busy','false');
      const error=node('p','comparison-error','Фото тимчасово недоступні. Оберіть іншу роботу.');error.setAttribute('role','status');frame.replaceChildren(error);status.textContent='';
      if(rangeFocused)close.focus({preventScroll:true});
    });
    disposeView=()=>{active=false;range.disabled=true;release();controller.abort();};
  }
  function openWork(index,button) {
    if(!paired(cases[index])||!dialog.showModal)return;
    opener=button;savedScroll={left:scrollX,top:scrollY};showWork(index);document.body.classList.add('case-view-open');dialog.showModal();close.focus({preventScroll:true});
  }
  const restore=()=>{
    disposeView();body.replaceChildren();document.body.classList.remove('case-view-open');
    opener?.focus({preventScroll:true});if(savedScroll)window.scrollTo({...savedScroll,behavior:'instant'});savedScroll=null;scheduleBooking();
  };
  close.addEventListener('click',()=>dialog.close());
  dialog.addEventListener('close',restore);
  previous.addEventListener('click',()=>{if(current>0)showWork(current-1);});
  next.addEventListener('click',()=>{if(current<cases.length-1)showWork(current+1);});
  dialog.addEventListener('keydown',event=>{
    if(event.key==='Tab'){
      const controls=[...dialog.querySelectorAll('button:not(:disabled),input:not(:disabled)')].filter(el=>el.getClientRects().length);
      const first=controls[0],last=controls[controls.length-1],focused=document.activeElement;
      if(event.shiftKey&&(focused===first||!dialog.contains(focused))){event.preventDefault();last?.focus({preventScroll:true});}
      else if(!event.shiftKey&&(focused===last||!dialog.contains(focused))){event.preventDefault();first?.focus({preventScroll:true});}
      return;
    }
    if(event.target.matches('input[type="range"]'))return;
    const target=event.key==='ArrowLeft'?current-1:event.key==='ArrowRight'?current+1:null;
    if(target===null)return;
    event.preventDefault();if(target>=0&&target<cases.length)showWork(target);
  });
  cases.forEach((item,index)=>{
    const card=node('button','case-card');card.type='button';card.id='case-card-'+(index+1);
    card.setAttribute('aria-haspopup','dialog');card.setAttribute('aria-controls',dialog.id);card.setAttribute('aria-label','Відкрити роботу '+(index+1)+' — порівняння до та після');
    const thumb=node('span','case-thumb');
    if(paired(item)){
      for(const [side,photo] of [['До',item.before],['Після',item.after]]){const half=node('span','case-thumb-half'),image=contentImage(photo);image.addEventListener('error',()=>thumb.replaceChildren(node('span','case-thumb-error','Фото тимчасово недоступні')),{once:true});half.append(image,node('span','case-thumb-label',side));thumb.append(half);}
    }else{thumb.append(node('span','comparison-placeholder','Матеріали готуються'));card.disabled=true;}
    const caption=node('span','case-card-caption');caption.append(node('span','case-title',text(item.title,120)||'Робота '+(index+1)),node('span','case-card-open','Переглянути ↗'));
    card.append(thumb,caption);card.addEventListener('click',()=>openWork(index,card));list.append(card);
  });
  disposeCases=()=>{disposeView();if(dialog.open)dialog.close();dialog.remove();document.body.classList.remove('case-view-open');};
}
function renderTeam(entries) {
  const list=document.getElementById('team-profiles');list.replaceChildren();
  const fallback=[{id:'olena',name:'Олена',role:'Тімлідер'},{id:'master',role:'Майстер'}];
  (Array.isArray(entries)&&entries.length?entries.slice(0,6):fallback).forEach((person,index)=>{
    person=person&&typeof person==='object'?person:{};
    const known=person.id==='olena',name=text(person.name,100)||(known?'Олена':'Ім’я майстра додамо'),role=text(person.role,100)||(known?'Тімлідер':'Майстер');
    const card=node('article','team-profile'),portrait=node('div','team-portrait');
    function portraitPlaceholder(unavailable = false) {
      portrait.replaceChildren(node('span','portrait-number','0'+(index+1)),node('span','portrait-caption',unavailable?'Фото тимчасово недоступне.':'Місце для погодженого портрета'));
    }
    if(person.status==='ready'&&validPhoto(person.portrait)) {
      const image = contentImage(person.portrait);
      const unavailable = () => { if (portrait.contains(image)) portraitPlaceholder(true); };
      image.addEventListener('error',unavailable,{once:true});
      image.addEventListener('load',() => image.decode().catch(unavailable),{once:true});
      portrait.append(image);
    } else portraitPlaceholder();
    const copy=node('div','team-copy');if(person.status!=='ready')copy.append(draftBadge('Профіль очікує матеріалів'));copy.append(node('p','team-role',role),node('h3','',name));
    const specialties=Array.isArray(person.specialties)?person.specialties.map(s=>text(s,100)).filter(Boolean).slice(0,5):[];
    if(person.status==='ready'&&specialties.length)copy.append(node('p','team-specialties',specialties.join(' · ')));
    else copy.append(node('p','team-slot','Спеціалізацію додамо після погодження.'));
    copy.append(node('p','team-bio',person.status==='ready'&&text(person.bio)?text(person.bio):'Коротку розповідь про майстра готуємо. Досвід, відзнаки та кваліфікації без підтвердження не зазначаємо.'));
    card.append(portrait,copy);list.append(card);
  });
}
function renderFAQ(entries) {
  const valid=Array.isArray(entries)?entries.filter(item=>item&&text(item.question,180)&&['ready','existing-facts'].includes(item.status)&&text(item.answer,1600)).slice(0,12):[];
  if(!valid.length)return;
  const list=document.getElementById('content-faq');list.replaceChildren();
  valid.forEach(item=>{
    const d=node('details'),answer=node('div','faq-answer');
    d.append(node('summary','',text(item.question,180)));answer.append(node('p','',text(item.answer,1600)));
    (Array.isArray(item.paragraphs)?item.paragraphs:[]).slice(0,6).forEach(value=>{if(text(value,1600))answer.append(node('p','',text(value,1600)));});
    const points=(Array.isArray(item.items)?item.items:[]).filter(point=>text(point?.label,100)&&text(point?.text,1200)).slice(0,12);
    if(points.length){
      const items=node('ul','faq-answer-list');
      points.forEach(point=>{const li=node('li');li.append(node('strong','',text(point.label,100)+'. '),document.createTextNode(text(point.text,1200)));items.append(li);});
      answer.append(items);
    }
    d.append(answer);list.append(d);
  });
}
renderCases([]);renderTeam([]);
try {
  const content = window.qsStudioContent;
  if(content?.schema!=='qs.content.v1')throw Error('schema');
  renderCases(content.cases);renderTeam(content.team);renderFAQ(content.faq);scheduleBooking();
} catch {
  document.getElementById('content-load-status').textContent='Нові матеріали поки недоступні. Поточні роботи, прайс та контакти залишаються доступними.';
}
