import {addTerritoryLayers} from './territory-map.js';
const map=new maplibregl.Map({container:'map',style:{version:8,sources:{},layers:[{id:'bg',type:'background',paint:{'background-color':'#eee9f6'}}]},center:[-12.86,10.06],zoom:16});
map.on('load',async()=>{try{const r=await fetch('/web/territory-synthetic.geojson');if(!r.ok)throw Error();addTerritoryLayers(map,await r.json());document.querySelector('#status').textContent='Couches expérimentales chargées';}catch{document.querySelector('#status').textContent='Données indisponibles';}});
