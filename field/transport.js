export function captureTransport(token, fetcher=fetch) {
  return async payload => {
    const response=await fetcher('/v1/demo/captures',{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+token},body:JSON.stringify(payload),cache:'no-store'});
    if(!response.ok)throw new Error('Synchronisation refusée : '+response.status);
    return response.json();
  };
}
export async function syncPending(db, token, syncCapture, fetcher=fetch) {
  const pending=await new Promise((resolve,reject)=>{const r=db.transaction('captures').objectStore('captures').getAll();r.onsuccess=()=>resolve(r.result.filter(x=>x.status==='local'));r.onerror=()=>reject(r.error);});
  let synced=0, failed=0;
  for(const record of pending) {
    try {
      const updated=await syncCapture(record,captureTransport(token,fetcher));
      await new Promise((resolve,reject)=>{const tx=db.transaction('captures','readwrite');tx.objectStore('captures').put(updated);tx.oncomplete=resolve;tx.onerror=()=>reject(tx.error);tx.onabort=()=>reject(tx.error);});
      synced++;
    } catch { failed++; }
  }
  return {synced,failed};
}
