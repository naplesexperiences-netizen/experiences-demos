"""Collega le tabelle estratte (AT Caserta) all'anagrafe MIM e scrive tabelle e riepiloghi in tabelle/.
Uso: python3 -I costruisci_tabelle.py <lavoro> <cartella_repo>
<lavoro>: nomine.csv, report.csv, disp_ata.csv (script estrai_*), SCUANAGRAFESTAT20262720260901.csv."""
import csv, re, sys, os, collections as C
W, OUT = sys.argv[1], sys.argv[2]
T = os.path.join(OUT, "tabelle"); os.makedirs(T, exist_ok=True)
anag, ist = {}, {}
for r in csv.DictReader(open(f"{W}/SCUANAGRAFESTAT20262720260901.csv", encoding="utf-8", errors="replace")):
    if r["PROVINCIA"] == "CASERTA": anag[r["CODICESCUOLA"]] = r
for r in anag.values():
    i = ist.setdefault(r["CODICEISTITUTORIFERIMENTO"], {"nome": r["DENOMINAZIONEISTITUTORIFERIMENTO"], "comuni": C.Counter(), "dir": None})
    i["comuni"][(r["DESCRIZIONECOMUNE"], r["CODICECOMUNESCUOLA"])] += 1
    if r["INDICAZIONESEDEDIRETTIVO"] == "SI" or r["CODICESCUOLA"] == r["CODICEISTITUTORIFERIMENTO"]:
        i["dir"] = (r["DESCRIZIONECOMUNE"], r["CODICECOMUNESCUOLA"])
ist4 = C.defaultdict(set)
for c in ist: ist4[c[4:8]].add(c)
def info(cod):
    if cod in anag:
        a = anag[cod]
        return dict(denominazione_ufficiale=a["DENOMINAZIONESCUOLA"], grado=a["DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA"],
                    comune=a["DESCRIZIONECOMUNE"], cod_catastale=a["CODICECOMUNESCUOLA"], cod_istituto=a["CODICEISTITUTORIFERIMENTO"],
                    istituto=a["DENOMINAZIONEISTITUTORIFERIMENTO"], aggancio_anagrafe="codice")
    if cod in ist:
        i = ist[cod]; com, cat = i["dir"] or i["comuni"].most_common(1)[0][0]
        return dict(denominazione_ufficiale=i["nome"], grado="ISTITUTO (sede di riferimento)", comune=com, cod_catastale=cat,
                    cod_istituto=cod, istituto=i["nome"], aggancio_anagrafe="codice istituto")
    if len(ist4.get(cod[4:8], ())) == 1:
        x = info(next(iter(ist4[cod[4:8]])))
        x["denominazione_ufficiale"] = x["istituto"] + {"AA": " (sez. infanzia)", "EE": " (sez. primaria)", "MM": " (sez. secondaria I gr.)"}.get(cod[2:4], "")
        x["aggancio_anagrafe"] = "istituto"; return x
    return dict(denominazione_ufficiale="", grado="", comune="", cod_catastale="", cod_istituto="", istituto="", aggancio_anagrafe="")
def write(name, rows, fields):
    with open(f"{T}/{name}", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(name, len(rows))
with open(f"{T}/anagrafe_scuole_statali_caserta_2026-27.csv", "w", newline="") as f:
    cols = ["CODICESCUOLA","DENOMINAZIONESCUOLA","DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA","DESCRIZIONECARATTERISTICASCUOLA",
            "DESCRIZIONECOMUNE","CODICECOMUNESCUOLA","INDIRIZZOSCUOLA","CAPSCUOLA","CODICEISTITUTORIFERIMENTO","DENOMINAZIONEISTITUTORIFERIMENTO","INDICAZIONESEDEDIRETTIVO"]
    w = csv.writer(f); w.writerow([c.lower() for c in cols])
    for c in sorted(anag): w.writerow([anag[c][k] for k in cols])
print("anagrafe", len(anag), "istituti", len(ist))
nom = list(csv.DictReader(open(f"{W}/nomine.csv")))
for r in nom: r.update(info(r["cod_scuola"]))
write("nomine_supplenze_docenti_2026-27.csv", nom, list(nom[0].keys()))
rep = list(csv.DictReader(open(f"{W}/report.csv")))
for r in rep: r.update(info(r["cod_scuola"]))
write("disponibilita_supplenze_per_bollettino_2026-27.csv", rep, list(rep[0].keys()))
da = list(csv.DictReader(open(f"{W}/disp_ata.csv")))
for r in da: r.update(info(r["cod_scuola"]))
write("disponibilita_ata_2026-27.csv", da, list(da[0].keys()))
miss = sorted({r["cod_scuola"] for r in nom + rep + da if not r["comune"]})
print("codici non in anagrafe:", len(miss), miss[:30])
f = lambda s: float(s or 0)
KEYS = ["nomine_30_06","nomine_31_08","spezzoni","ore_spezzoni","nomine_sostegno",
        "posti_offerti_bollettino1","spezzoni_offerti_bollettino1","ata_td_posti","ata_td_cs","ata_td_aa","ata_td_at","ata_td_altri","ata_ruolo_posti"]
def agg(keyf):
    g = C.defaultdict(C.Counter)
    for r in nom:
        c = g[keyf(r)]
        c[{"AL 30/06": "nomine_30_06", "AL 31/08": "nomine_31_08", "SPEZZONE": "spezzoni"}.get(r["contratto"], "altro")] += 1
        if r["contratto"] == "SPEZZONE": c["ore_spezzoni"] += f(r["ore"])
        if r["sostegno"] == "SI": c["nomine_sostegno"] += 1
    for r in rep:
        if r["data_report"] != "2026-08-31": continue
        c = g[keyf(r)]
        c["posti_offerti_bollettino1"] += sum(f(r[k]) for k in ("posti_interni_31_08","posti_interni_30_06","coe_31_08","coe_30_06","posti_orario_30_06"))
        c["spezzoni_offerti_bollettino1"] += f(r["spezzoni_n"])
    for r in da:
        c = g[keyf(r)]
        if r["procedura"] == "supplenze t.d.":
            c["ata_td_posti"] += f(r["posti"]); c[{"CS": "ata_td_cs", "AA": "ata_td_aa", "AT": "ata_td_at"}.get(r["profilo"], "ata_td_altri")] += f(r["posti"])
        elif r["procedura"] == "immissioni in ruolo": c["ata_ruolo_posti"] += f(r["posti"])
    return g
fmt = lambda c: {k: (int(c[k]) if float(c[k]).is_integer() else round(c[k], 1)) for k in KEYS}
g = agg(lambda r: r["cod_istituto"] or r["cod_scuola"])
rows = sorted(({"cod_istituto": k, "istituto": info(k)["istituto"], "comune": info(k)["comune"], **fmt(c)} for k, c in g.items()), key=lambda r: (r["comune"], r["istituto"]))
write("riepilogo_istituti_2026-27.csv", rows, ["cod_istituto","istituto","comune"] + KEYS)
g = agg(lambda r: (r["comune"], r["cod_catastale"]))
rows = sorted(({"comune": k[0], "cod_catastale": k[1], **fmt(c)} for k, c in g.items()), key=lambda r: r["comune"])
write("riepilogo_comuni_2026-27.csv", rows, ["comune","cod_catastale"] + KEYS)
gk = C.defaultdict(C.Counter)
for r in nom:
    c = gk[r["classe_cod"]]; c["nomine"] += 1
    c[{"AL 30/06": "al_30_06", "AL 31/08": "al_31_08", "SPEZZONE": "spezzoni"}.get(r["contratto"], "altro")] += 1
    if r["contratto"] == "SPEZZONE": c["ore_spezzoni"] += f(r["ore"])
for r in rep:
    if r["data_report"] == "2026-08-31":
        c = gk[r["classe_cod"]]
        c["posti_offerti_bollettino1"] += sum(f(r[k]) for k in ("posti_interni_31_08","posti_interni_30_06","coe_31_08","coe_30_06","posti_orario_30_06"))
        c["spezzoni_offerti_bollettino1"] += f(r["spezzoni_n"])
K2 = ["nomine","al_30_06","al_31_08","spezzoni","altro","ore_spezzoni","posti_offerti_bollettino1","spezzoni_offerti_bollettino1"]
rows = sorted(({"classe_cod": k, **{x: (int(c[x]) if float(c[x]).is_integer() else round(c[x], 1)) for x in K2}} for k, c in gk.items() if k), key=lambda r: -r["nomine"])
write("riepilogo_classi_2026-27.csv", rows, ["classe_cod"] + K2)
