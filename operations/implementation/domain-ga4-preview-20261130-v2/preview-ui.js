'use strict';
const frame=document.getElementById('preview'),log=document.getElementById('events');
frame.addEventListener('load',()=>{
  const child=frame.contentWindow;
  log.textContent=JSON.stringify(Array.from(child.dataLayer||[],a=>Array.from(a)),null,2);
  child.addEventListener('qs:local-measurement',event=>{
    log.textContent+='\n'+JSON.stringify(event.detail);
  });
});
