"""Confini comunali (openpolis, limits_R_xx) ridotti per il sito: coordinate a 3 decimali
(circa 100 m), punti ripetuti tolti. Arrotondare tutti i vertici allo stesso modo lascia i confini condivisi combacianti.
Uso: python3 comuni_geo.py <out.json> <limits_R_xx_municipalities.geojson ...>  (una o più regioni)"""
import json, sys
def ring(r):
    out = []
    for x, y in r:
        p = [round(x, 3), round(y, 3)]
        if not out or out[-1] != p: out.append(p)
    return out if len(out) >= 4 else None
def poly(p):
    rs = [ring(r) for r in p]
    return [r for r in rs if r] if rs[0] else None
feat = []
for f in (f for fn in sys.argv[2:] for f in json.load(open(fn))["features"]):
    gm, p = f["geometry"], f["properties"]
    if gm["type"] == "Polygon": c = poly(gm["coordinates"]); gm = {"type": "Polygon", "coordinates": c}
    else:
        c = [q for q in (poly(x) for x in gm["coordinates"]) if q]; gm = {"type": "MultiPolygon", "coordinates": c}
    feat.append({"type": "Feature", "properties": {"nome": p["name"], "cat": p["com_catasto_code"], "prov": p["prov_acr"], "reg": p["reg_name"]}, "geometry": gm})
json.dump({"type": "FeatureCollection", "features": feat}, open(sys.argv[1], "w"), ensure_ascii=False, separators=(",", ":"))
print(len(feat))
