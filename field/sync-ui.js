import {syncPending} from './transport.js';
import {syncCapture} from './sync.js';
const button=document.querySelector('#sync');
button.addEventListener('click',async()=>{
 const token=document.querySelector('#token');
 const value=token.value;token.value='';button.disabled=true;
 try{
  const db=await new Promise((resolve,reject)=>{const r=indexedDB.open('ga360-demo',1);r.onupgradeneeded=()=>r.result.createObjectStore('captures',{keyPath:'id'});r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error)});
  try{const r=await syncPending(db,value,syncCapture);document.querySelector('#sync-status').textContent=r.synced+' synchronisé(s), '+r.failed+' à réessayer';}finally{db.close()}
 }catch{document.querySelector('#sync-status').textContent='Synchronisation indisponible';}finally{button.disabled=false}
});
