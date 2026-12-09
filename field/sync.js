export async function syncCapture(capture, transport) {
  if (!capture || capture.synthetic !== true || !capture.id || !Number.isFinite(capture.lon) || !Number.isFinite(capture.lat) || Math.abs(capture.lon)>180 || Math.abs(capture.lat)>90) throw new Error('Invalid experimental capture');
  const response = await transport({id:capture.id,lon:capture.lon,lat:capture.lat,synthetic:true});
  if (!response || response.id !== capture.id || !['created','duplicate'].includes(response.status)) throw new Error('Capture not acknowledged');
  return {...capture,status:'synced'};
}
