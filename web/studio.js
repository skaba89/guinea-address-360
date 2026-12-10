import {addTerritoryLayers} from './territory-map.js';
const status=document.querySelector('#studio-status');
if(!globalThis.maplibregl){status.textContent='Bibliothèque cartographique indisponible.';}else{
 const center=[-12.86,10.06];
 const map=new maplibregl.Map({container:'map',style:{version:8,sources:{},layers:[{id:'bg',type:'background',paint:{'background-color':'#eee9f6'}}]},center,zoom:16});
 map.addControl(new maplibregl.NavigationControl());
 map.on('load',async()=>{try{
 const r=await fetch('/web/territory-synthetic.geojson');if(!r.ok)throw Error();
 addTerritoryLayers(map,await r.json());
 for(const [id,layer] of [['roads','territory-roads'],['buildings','territory-buildings']]){
 const toggle=document.querySelector('#'+id);const apply=()=>map.setLayoutProperty(layer,'visibility',toggle.checked?'visible':'none');toggle.addEventListener('change',apply);apply();
 map.on('click',layer,e=>{status.textContent='Objet expérimental : '+String(e.features[0].id)});
 }
 document.querySelector('#reset').onclick=()=>map.easeTo({center,zoom:16});
 status.textContent='Couches expérimentales disponibles.';
 }catch{status.textContent='Impossible de charger les couches.'}});
}
