export function addTerritoryLayers(map,data) {
  map.addSource('territory',{type:'geojson',data});
  map.addLayer({id:'territory-buildings',type:'fill',source:'territory',filter:['==',['get','kind'],'building'],paint:{'fill-color':'#7355ad','fill-opacity':0.55}});
  map.addLayer({id:'territory-roads',type:'line',source:'territory',filter:['==',['get','kind'],'road'],paint:{'line-color':'#43335a','line-width':4}});
}
