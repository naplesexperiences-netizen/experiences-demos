"""Collega le tabelle estratte all'anagrafe MIM e scrive tabelle e riepiloghi in tabelle/.
Uso: python3 -I costruisci_tabelle.py <lavoro> <cartella_repo>
<lavoro> deve contenere: nomine.csv, disp_doc.csv, disp_ata.csv (output degli script estrai_*),
SCUANAGRAFESTAT20262720260901.csv (anagrafe MIM nazionale) e p65.geojson (openpolis)."""
import csv, json, re, sys, os, collections as C
W, OUT = sys.argv[1], sys.argv[2]
T = os.path.join(OUT, "tabelle"); os.makedirs(T, exist_ok=True)
# --- anagrafe ---
anag, ist = {}, {}
for r in csv.DictReader(open(f"{W}/SCUANAGRAFESTAT20262720260901.csv", encoding="utf-8", errors="replace")):
    if r["PROVINCIA"] != "SALERNO": continue
    anag[r["CODICESCUOLA"]] = r
for r in anag.values():
    i = ist.setdefault(r["CODICEISTITUTORIFERIMENTO"], {"nome": r["DENOMINAZIONEISTITUTORIFERIMENTO"], "comuni": C.Counter(), "dir": None})
    i["comuni"][(r["DESCRIZIONECOMUNE"], r["CODICECOMUNESCUOLA"])] += 1
    if r["INDICAZIONESEDEDIRETTIVO"] == "SI" or r["CODICESCUOLA"] == r["CODICEISTITUTORIFERIMENTO"]:
        i["dir"] = (r["DESCRIZIONECOMUNE"], r["CODICECOMUNESCUOLA"])
ist4 = C.defaultdict(set)
for c in ist: ist4[c[4:8]].add(c)
def info(cod):
    if cod not in anag and cod not in ist and len(ist4.get(cod[4:8], ())) == 1:
        x = info(next(iter(ist4[cod[4:8]])))
        x["denominazione_ufficiale"] = x["istituto"] + {"AA": " (sez. infanzia)", "EE": " (sez. primaria)", "MM": " (sez. secondaria I gr.)"}.get(cod[2:4], "")
        x["aggancio_anagrafe"] = "istituto"; return x
    if cod in anag:
        a = anag[cod]
        return dict(denominazione_ufficiale=a["DENOMINAZIONESCUOLA"], grado=a["DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA"],
                    comune=a["DESCRIZIONECOMUNE"], cod_catastale=a["CODICECOMUNESCUOLA"],
                    cod_istituto=a["CODICEISTITUTORIFERIMENTO"], istituto=a["DENOMINAZIONEISTITUTORIFERIMENTO"], aggancio_anagrafe="codice")
    if cod in ist:
        i = ist[cod]; com, cat = i["dir"] or i["comuni"].most_common(1)[0][0]
        return dict(denominazione_ufficiale=i["nome"], grado="ISTITUTO (sede di riferimento)", comune=com, cod_catastale=cat,
                    cod_istituto=cod, istituto=i["nome"], aggancio_anagrafe="codice istituto")
    return dict(denominazione_ufficiale="", grado="", comune="", cod_catastale="", cod_istituto="", istituto="", aggancio_anagrafe="")

def write(name, rows, fields):
    with open(f"{T}/{name}", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(name, len(rows))
with open(f"{T}/anagrafe_scuole_statali_salerno_2026-27.csv", "w", newline="") as f:
    cols = ["CODICESCUOLA","DENOMINAZIONESCUOLA","DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA","DESCRIZIONECARATTERISTICASCUOLA",
            "DESCRIZIONECOMUNE","CODICECOMUNESCUOLA","INDIRIZZOSCUOLA","CAPSCUOLA","CODICEISTITUTORIFERIMENTO","DENOMINAZIONEISTITUTORIFERIMENTO","INDICAZIONESEDEDIRETTIVO"]
    w = csv.writer(f); w.writerow([c.lower() for c in cols])
    for c in sorted(anag): w.writerow([anag[c][k] for k in cols])
print("anagrafe", len(anag), "istituti", len(ist))
# --- descrizioni classi (dai testi dei bollettini dove leggibili, poi dalle disponibilità) ---
# --- nomine ---
nom = list(csv.DictReader(open(f"{W}/nomine.csv")))
for r in nom: r.update(info(r["cod_scuola"]))
NF = list(nom[0].keys())
write("nomine_supplenze_docenti_2026-27.csv", nom, NF)
# --- disponibilità docenti ---
dd = list(csv.DictReader(open(f"{W}/disp_doc.csv")))
stop = {"IIS","LICEO","LS","IM","ITI","IPSAR","IPSIA","ITC","ITCG","IST","ISTITUTO","SUPERIORE","OMNICOMPRENSIVO","DE","DI","DA","DEL","DELLA","E"}
def tok(s): return {t for t in re.findall(r"[A-Z]{3,}", s.upper().replace("'", " ")) if t not in stop}
sec = {c: i for c, i in ist.items() if c[2:4] in ("IS","PS","PC","TD","TF","RH","RI","SL","PM","TL","RA","VC","SD","PQ","TE","TA","TB","IC")}
MANUALE = {  # nome nel file -> istituto (verificati a mano sull'anagrafe; Lamia = IPSASR Profagri)
    "IIS VIRGILIO MARONE": "SAIS00100B", "IIS GLORIOSO": "SAIS024004", "ITT OMINICOMPRENSIVO": "SATN02000X",
    "LS OMNICOMPRENSIVO": "SAPS070007", "IPSS OMINICOMPRENSIVO": "SARC12000G", "LICEO ALFANO I": "SAPM020007",
    "IPSASR LAMIA": "SARA010005", "LC TASSO": "SAPC12000X", "IM OMICOMPRENSIVO": "SAPM10000V"}
for r in dd:
    if not r["cod_scuola"] and r["scuola_testo"] in MANUALE: r["cod_scuola"] = MANUALE[r["scuola_testo"]]
    if not r["cod_scuola"] and r["scuola_testo"]:
        com = r["comune_testo"].upper().replace("VALLO LUCANIA", "VALLO DELLA LUCANIA")
        cand = [(len(tok(r["scuola_testo"]) & tok(i["nome"])), c) for c, i in sec.items()
                if any(com and (com in k[0] or k[0].startswith(com)) for k in i["comuni"])]
        cand.sort(reverse=True)
        if cand and cand[0][0] > 0 and (len(cand) == 1 or cand[1][0] < cand[0][0]): r["cod_scuola"] = cand[0][1]
    r.update(info(r["cod_scuola"]))
write("disponibilita_docenti_2026-27.csv", dd, list(dd[0].keys()))
print("  senza codice scuola:", sum(1 for r in dd if not r["cod_scuola"]), [r["scuola_testo"] + "|" + r["comune_testo"] for r in dd if not r["cod_scuola"]])
# --- disponibilità ATA ---
da = list(csv.DictReader(open(f"{W}/disp_ata.csv")))
for r in da: r.update(info(r["cod_scuola"]))
write("disponibilita_ata_2026-27.csv", da, list(da[0].keys()))
miss = {r["cod_scuola"] for r in nom + dd + da if r["cod_scuola"] and not r["comune"]}
print("codici non in anagrafe:", len(miss), sorted(miss)[:40])
# --- riepiloghi ---
f = lambda s: float(s or 0)
KEYS = ["nomine_30_06","nomine_31_08","spezzoni","ore_spezzoni","nomine_sostegno",
        "doc_posti_disp","doc_ore_disp","doc_cattedre_disp",
        "ata_td_posti_31_08","ata_td_posti_30_06","ata_td_ore_pt","ata_td_cs","ata_td_aa","ata_td_at","ata_td_altri","ata_ruolo_posti"]
def agg(keyf):
    g = C.defaultdict(lambda: C.Counter())
    for r in nom:
        k = keyf(r); c = g[k]
        if r["contratto"] == "AL 30/06": c["nomine_30_06"] += 1
        elif r["contratto"] == "AL 31/08": c["nomine_31_08"] += 1
        elif r["contratto"] == "SPEZZONE": c["spezzoni"] += 1; c["ore_spezzoni"] += f(r["ore"])
        if r["sostegno"] == "SI": c["nomine_sostegno"] += 1
    for r in dd:
        c = g[keyf(r)]; c["doc_posti_disp"] += f(r["posti"]); c["doc_ore_disp"] += f(r["ore"])
        c["doc_cattedre_disp"] += f(r["cattedre_interne"]) + (1 if r["ore_cattedra_esterna"] else 0)
    for r in da:
        c = g[keyf(r)]
        if r["procedura"].startswith("supplenze"):
            n = f(r["posti_31_08"]) + f(r["posti_30_06"])
            c["ata_td_posti_31_08"] += f(r["posti_31_08"]); c["ata_td_posti_30_06"] += f(r["posti_30_06"]); c["ata_td_ore_pt"] += f(r["ore_part_time"])
            c[{"CS": "ata_td_cs", "AA": "ata_td_aa", "AT": "ata_td_at"}.get(r["profilo"], "ata_td_altri")] += n
        elif r["procedura"] == "immissioni in ruolo": c["ata_ruolo_posti"] += f(r["posti"])
    return g
def fmt(c): return {k: (int(c[k]) if float(c[k]).is_integer() else round(c[k], 1)) for k in KEYS}
gi = agg(lambda r: r["cod_istituto"] or r["cod_scuola"] or "?" + r.get("scuola_testo", ""))
rows = []
for k, c in gi.items():
    x = info(k) if not k.startswith("?") else {}
    rows.append({"cod_istituto": k, "istituto": x.get("istituto", k[1:]), "comune": x.get("comune", ""), **fmt(c)})
rows.sort(key=lambda r: (r["comune"], r["istituto"]))
write("riepilogo_istituti_2026-27.csv", rows, ["cod_istituto","istituto","comune"] + KEYS)
gc = agg(lambda r: (r["comune"], r["cod_catastale"]))
rows = [{"comune": k[0], "cod_catastale": k[1], **fmt(c)} for k, c in gc.items()]
rows.sort(key=lambda r: r["comune"])
write("riepilogo_comuni_2026-27.csv", rows, ["comune","cod_catastale"] + KEYS)
# per classe di concorso (solo docenti)
gk = C.defaultdict(C.Counter)
for r in nom:
    c = gk[r["classe_cod"]]; c["nomine"] += 1; c[{"AL 30/06": "al_30_06", "AL 31/08": "al_31_08", "SPEZZONE": "spezzoni"}.get(r["contratto"], "altro")] += 1
    if r["contratto"] == "SPEZZONE": c["ore_spezzoni"] += f(r["ore"])
for r in dd:
    c = gk[r["classe_cod"] or ({"infanzia": "AAAA/ADAA", "primaria": "EEEE/ADEE"}[r["ordine"]] if r["ordine"] in ("infanzia", "primaria") else "")]
    if r["ordine"] in ("infanzia", "primaria"):
        k = {"COMUNE": "AAAA" if r["ordine"] == "infanzia" else "EEEE", "SOSTEGNO": "ADAA" if r["ordine"] == "infanzia" else "ADEE",
             "LINGUA INGLESE": "EEIL"}[r["tipo_posto"]]
        gk["AAAA/ADAA" if False else k]; c = gk[k]
    c["disp_posti"] += f(r["posti"]); c["disp_ore"] += f(r["ore"]); c["disp_cattedre"] += f(r["cattedre_interne"]) + (1 if r["ore_cattedra_esterna"] else 0)
gk.pop("AAAA/ADAA", None); gk.pop("EEEE/ADEE", None)
K2 = ["nomine","al_30_06","al_31_08","spezzoni","altro","ore_spezzoni","disp_posti","disp_ore","disp_cattedre"]
rows = [{"classe_cod": k, **{x: (int(c[x]) if float(c[x]).is_integer() else round(c[x], 1)) for x in K2}} for k, c in gk.items() if k]
rows.sort(key=lambda r: -r["nomine"])
write("riepilogo_classi_2026-27.csv", rows, ["classe_cod"] + K2)
# --- geometria comuni (semplificata) ---
g = json.load(open(f"{W}/p65.geojson"))
def simp(ring):
    out = []
    for x, y in ring:
        p = [round(x, 4), round(y, 4)]
        if not out or p != out[-1]: out.append(p)
    return out[::2] + [out[-1]] if len(out) > 40 else out
for ft in g["features"]:
    geo = ft["geometry"]
    if geo["type"] == "Polygon": geo["coordinates"] = [simp(r) for r in geo["coordinates"]]
    else: geo["coordinates"] = [[simp(r) for r in p] for p in geo["coordinates"]]
    pr = ft["properties"]; ft["properties"] = {"name": pr["name"], "cat": pr["com_catasto_code"], "istat": pr["com_istat_code"]}
os.makedirs(f"{OUT}/geo", exist_ok=True)
json.dump(g, open(f"{OUT}/geo/comuni_salerno.geojson", "w"), separators=(",", ":"))
print("comuni geojson", len(g["features"]), os.path.getsize(f"{OUT}/geo/comuni_salerno.geojson"))
