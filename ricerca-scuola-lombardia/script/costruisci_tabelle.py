"""Tabelle della Lombardia: unisce le nomine estratte per provincia e le collega all'anagrafe MIM 2026/27.
Uso: python3 -I costruisci_tabelle.py <anagrafe SCUANAGRAFESTAT nazionale .csv> <nomine_XX.csv ...>"""
import csv, os, sys, collections as C
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tabelle")
PROV = {"BERGAMO": "BG", "BRESCIA": "BS", "COMO": "CO", "CREMONA": "CR", "LECCO": "LC", "LODI": "LO", "MANTOVA": "MN", "MILANO": "MI", "MONZA E DELLA BRIANZA": "MB", "PAVIA": "PV", "SONDRIO": "SO", "VARESE": "VA"}
anag = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["PROVINCIA"] in PROV]
A = {r["CODICESCUOLA"]: r for r in anag}
IST = {}
for r in anag: IST.setdefault(r["CODICEISTITUTORIFERIMENTO"], r)
cols = ["CODICESCUOLA", "DENOMINAZIONESCUOLA", "DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA", "DESCRIZIONECARATTERISTICASCUOLA",
        "DESCRIZIONECOMUNE", "CODICECOMUNESCUOLA", "INDIRIZZOSCUOLA", "CAPSCUOLA", "CODICEISTITUTORIFERIMENTO",
        "DENOMINAZIONEISTITUTORIFERIMENTO", "INDICAZIONESEDEDIRETTIVO", "PROVINCIA"]
with open(f"{B}/anagrafe_scuole_statali_lombardia_2026-27.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow([c.lower() for c in cols]); [w.writerow([r[c] for c in cols]) for r in anag]
def info(cod):
    r = A.get(cod)
    if r: return r, "codice"
    for k, v in IST.items():  # stesso istituto, plesso non in anagrafe 2026/27
        if k[4:8] == cod[4:8] and k[:2] == cod[:2]: return v, "istituto"
    return None, ""
rows, miss = [], C.Counter()
for fn in sys.argv[2:]:
    for r in csv.DictReader(open(fn)):
        a, how = info(r["cod_scuola"])
        if not a: miss[r["cod_scuola"]] += 1
        r.update({"denominazione_ufficiale": a["DENOMINAZIONESCUOLA"] if how == "codice" else "", "grado": a["DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA"] if how == "codice" else "",
                  "comune": a["DESCRIZIONECOMUNE"] if a else "", "cod_catastale": a["CODICECOMUNESCUOLA"] if a else "",
                  "cod_istituto": a["CODICEISTITUTORIFERIMENTO"] if a else "", "istituto": a["DENOMINAZIONEISTITUTORIFERIMENTO"] if a else "",
                  "aggancio_anagrafe": how})
        rows.append(r)
F = list(rows[0].keys())
with open(f"{B}/nomine_supplenze_docenti_2026-27.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=F); w.writeheader(); w.writerows(rows)
def riepilogo(nome, key, extra):
    g = C.defaultdict(C.Counter)
    for r in rows:
        k = key(r); c = g[k]; c["nomine"] += 1; c[r["contratto"] or "non indicato"] += 1
        if r["sostegno"] == "SI": c["sostegno"] += 1
        if r["contratto"] == "SPEZZONE": c["ore_spezzoni"] += float(r["ore"] or 0)
    K = ["nomine", "AL 31/08", "AL 30/06", "SPEZZONE", "ore_spezzoni", "sostegno"]
    with open(f"{B}/{nome}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(extra + [k.lower().replace(" ", "_").replace("/", "_") for k in K])
        for k, c in sorted(g.items(), key=lambda x: -x[1]["nomine"]): w.writerow(list(k) + [c[x] for x in K])
riepilogo("riepilogo_istituti_2026-27.csv", lambda r: (r["provincia"], r["cod_istituto"], r["istituto"], r["comune"]), ["provincia", "cod_istituto", "istituto", "comune"])
riepilogo("riepilogo_comuni_2026-27.csv", lambda r: (r["provincia"], r["comune"], r["cod_catastale"]), ["provincia", "comune", "cod_catastale"])
riepilogo("riepilogo_classi_2026-27.csv", lambda r: (r["provincia"], r["classe_cod"]), ["provincia", "classe_cod"])
print(len(anag), "plessi;", len(rows), "nomine", C.Counter(r["provincia"] for r in rows), C.Counter(r["aggancio_anagrafe"] for r in rows), "non trovati:", len(miss))
