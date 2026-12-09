from math import isfinite

def point_feature(identifier: str, lon: float, lat: float) -> dict:
    if not identifier.startswith('DEMO-') or not all(map(isfinite,(lon,lat))) or not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError('Invalid demo point')
    return {'type':'Feature','id':identifier,'geometry':{'type':'Point','coordinates':[lon,lat]},'properties':{'status':'synthetic'}}

def collection(features: list) -> dict:
    return {'type':'FeatureCollection','features':features}
