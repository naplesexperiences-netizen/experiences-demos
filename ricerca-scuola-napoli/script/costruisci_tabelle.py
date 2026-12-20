"""Costruisce le tabelle finali (anonime) e i dati della mappa."""
import csv, json, sys, os, collections as C, statistics as S
W, OUT = sys.argv[1], sys.argv[2]           # cartella di lavoro, cartella del repo
T = f"{OUT}/tabelle"; os.makedirs(T, exist_ok=True); os.makedirs(f"{OUT}/mappa", exist_ok=True)
m = {x['CODICESCUOLA']: x for x in csv.DictReader(open(f"{W}/anag_na_storico.csv"))}
ist = {}
for x in m.values(): ist.setdefault(x['CODICEISTITUTORIFERIMENTO'][4:8], x['CODICEISTITUTORIFERIMENTO'])
def where(code):
    if code in m: return m[code], "codice"
    i = ist.get(code[4:8])
    if i and i in m: return m[i], "istituto"
    return None, ""
import re
def fix(rows):
    desc = {}
    for r in rows:
        mm = re.match(r"([A-Z0-9]{4}) - (.*)", r.get("classe",""))
        if mm: desc.setdefault(mm.group(2).strip(), mm.group(1))
    for r in rows:
        if "scuola" in r and ("FINO" in r.get("contratto","").replace(" ","").upper() or "TERMINE" in r.get("contratto","").replace(" ","").upper()):
            r["scuola"] = re.sub(r"\s+", " ", re.sub(r"\bFINO\b", " ", r["scuola"])).strip(" -")
        c = r.get("contratto","").replace(" ","").upper()
        if c or "contratto_norm" in r:
            r["contratto_norm"] = ("SPEZZONE" if "SPEZZ" in c or (r.get("ore") and not c) else "AL 30/06" if "TERMINE" in c or "DIDATT" in c
                                   else "AL 31/08" if "ANNUAL" in c or "31/08" in c else r.get("contratto",""))
        if "classe_cod" in r and not r["classe_cod"] and r.get("classe"):
            t = r["classe"].strip(); hits = {v for k,v in desc.items() if t and (k.endswith(t) or t in k)}
            if len(hits) == 1: r["classe_cod"] = hits.pop()
            if r["classe_cod"].startswith("AD"): r["sostegno"] = "SI"
    return rows
def enrich(src, dst):
    rows = fix(list(csv.DictReader(open(src))))
    f = list(rows[0].keys()) + ["comune","cod_catastale_comune","cod_istituto","grado_scuola","denominazione_ufficiale","aggancio_anagrafe"]
    with open(dst, "w", newline="") as o:
        w = csv.DictWriter(o, fieldnames=f); w.writeheader()
        for r in rows:
            a, how = where(r["cod_scuola"])
            r.update(comune=a["DESCRIZIONECOMUNE"] if a else "", cod_catastale_comune=a["CODICECOMUNESCUOLA"] if a else "",
                     cod_istituto=a["CODICEISTITUTORIFERIMENTO"] if a else "",
                     grado_scuola=a["DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA"] if a and how=="codice" else "",
                     denominazione_ufficiale=(a["DENOMINAZIONESCUOLA"] if how=="codice" else a["DENOMINAZIONEISTITUTORIFERIMENTO"]+{"AA":" (sez. infanzia)","EE":" (sez. primaria)","MM":" (sez. secondaria I gr.)"}.get(r["cod_scuola"][2:4]," (istituto)")) if a else r["scuola"],
                     aggancio_anagrafe=how)
            w.writerow(r)
    return rows
B = enrich(f"{W}/tabelle/bollettino.csv", f"{T}/nomine_bollettini_gps.csv")
CS = enrich(f"{W}/tabelle/continuita_sostegno.csv", f"{T}/nomine_continuita_sostegno.csv")
enrich(f"{W}/tabelle/rettifiche.csv", f"{T}/rettifiche_bollettini.csv")
import shutil; shutil.copy(f"{W}/tabelle/ultimi_nominati.csv", f"{T}/ultimi_nominati_posto_intero.csv")
shutil.copy(f"{W}/anag_na_storico.csv", f"{T}/anagrafe_scuole_napoli_2021-2027.csv")
# docenti di ruolo per età
with open(f"{T}/docenti_ruolo_eta_napoli_2024-25.csv","w",newline="") as o:
    rr=[x for x in csv.DictReader(open(f"{W}/doctit.csv")) if x['PROVINCIA']=='NAPOLI']
    w=csv.DictWriter(o,fieldnames=list(rr[0].keys())); w.writeheader(); [w.writerow(x) for x in rr]
# riepiloghi
def num(v):
    try: return float(v)
    except: return None
def summ(rows, keys, dst):
    g = C.defaultdict(list)
    for r in rows: g[tuple(r[k] for k in keys)].append(r)
    with open(dst,"w",newline="") as o:
        w=csv.writer(o); w.writerow(list(keys)+["nomine","sostegno","spezzoni","al_31_08","al_30_06","punteggio_mediano"])
        for k,v in sorted(g.items()):
            p=[x for x in (num(r["punteggio"]) for r in v) if x is not None]
            w.writerow(list(k)+[len(v),sum(r["sostegno"]=="SI" for r in v),sum(r["contratto_norm"]=="SPEZZONE" for r in v),
                       sum(r["contratto_norm"]=="AL 31/08" for r in v),sum(r["contratto_norm"]=="AL 30/06" for r in v),
                       S.median(p) if p else ""])
B = list(csv.DictReader(open(f"{T}/nomine_bollettini_gps.csv")))
summ(B, ["anno_scolastico","comune"], f"{T}/riepilogo_per_comune_anno.csv")
summ(B, ["anno_scolastico","classe_cod"], f"{T}/riepilogo_per_classe_anno.csv")
summ(B, ["anno_scolastico","cod_scuola","denominazione_ufficiale","comune"], f"{T}/riepilogo_per_scuola_anno.csv")
summ(B, ["anno_scolastico","n_documento","data_documento"], f"{T}/riepilogo_per_bollettino.csv")
# dati mappa: per comune e anno, con elenco scuole e classi
data = {}
for r in B:
    if not r["cod_catastale_comune"]: continue
    y = r["anno_scolastico"]; c = r["cod_catastale_comune"]
    d = data.setdefault(y, {}).setdefault(c, {"n":0,"sost":0,"sp":0,"scuole":C.Counter(),"nomi":{}, "classi":C.Counter(), "boll":C.Counter()})
    d["n"]+=1; d["sost"]+= r["sostegno"]=="SI"; d["sp"]+= r["contratto_norm"]=="SPEZZONE"
    d["scuole"][r["cod_scuola"]]+=1; d["nomi"][r["cod_scuola"]]=r["denominazione_ufficiale"]; d["classi"][r["classe_cod"]]+=1; d["boll"][r["n_documento"]]+=1
mapdata = {y:{c:{"n":d["n"],"sost":d["sost"],"sp":d["sp"],
   "scuole":[[k,d["nomi"][k],v] for k,v in d["scuole"].most_common()],
   "classi":d["classi"].most_common(8),"boll":sorted((int(k),v) for k,v in d["boll"].items())} for c,d in cs.items()} for y,cs in data.items()}
cls = {}
for r in B:
    if r["classe_cod"] and r["classe_cod"] not in cls: cls[r["classe_cod"]] = r["classe"][:80]
U = list(csv.DictReader(open(f"{T}/ultimi_nominati_posto_intero.csv")))
json.dump({"comuni":mapdata,"classi":cls,"ultimi":[[int(u["n_bollettino"]),u["classe_cod"],u["tipo_grad"],u["fascia"],u["punteggio"]] for u in U]},
          open(f"{OUT}/mappa/dati.json","w"), separators=(",",":"), ensure_ascii=False)
shutil.copy(f"{W}/comuni_na_light.geojson", f"{OUT}/mappa/comuni.json")
tot = C.Counter(r["anno_scolastico"] for r in B); print(dict(tot))
print("aggancio", C.Counter(r["aggancio_anagrafe"] for r in B))
print("continuita", C.Counter(r["anno_scolastico"] for r in csv.DictReader(open(f"{T}/nomine_continuita_sostegno.csv"))))
