"""Dalle righe estratte dai bollettini della mobilità (mob_estrai.py) costruisce le tabelle anonime in tabelle/.

Uso: python3 mobilita_tabelle.py righe_estratte.csv sedi_ata_grezze.csv
Nessun nome, cognome o data di nascita entra in queste tabelle: l'età è solo in fasce di 5 anni.
"""
import csv, json, os, re, sys, collections as C

BASE = os.path.join(os.path.dirname(__file__), "..")
TAB = os.path.join(BASE, "tabelle")
src, sedi_src = sys.argv[1], sys.argv[2]

# anagrafe: codice scuola -> (denominazione, cod. catastale comune, comune), dall'anno più recente
anag = {}
for r in sorted(csv.DictReader(open(os.path.join(TAB, "anagrafe_scuole_napoli_2021-2027.csv"))), key=lambda r: r["ANNOSCOLASTICO"]):
    anag[r["CODICESCUOLA"]] = (r["DENOMINAZIONESCUOLA"], r["CODICECOMUNESCUOLA"], r["DESCRIZIONECOMUNE"].title())
    anag.setdefault(r["CODICEISTITUTORIFERIMENTO"], (r["DENOMINAZIONEISTITUTORIFERIMENTO"], r["CODICECOMUNESCUOLA"], r["DESCRIZIONECOMUNE"].title()))
comuni = {f["properties"]["cat"]: f["properties"]["nome"] for f in json.load(open(os.path.join(BASE, "mappa", "comuni.json")))["features"]}

ORD_FILE = {"infanzia": "INFANZIA", "primaria": "PRIMARIA", "secondaria I grado": "SECONDARIA I GRADO", "secondaria II grado": "SECONDARIA II GRADO"}

PROV = set("""AG AL AN AO AP AQ AR AT AV BA BG BI BL BN BO BR BS BT BZ CA CB CE CH CL CN CO CR CS CT CZ EN FC FE FG FI FM FR GE GO GR
IM IS KR LC LE LI LO LT LU MB MC ME MI MN MO MS MT NA NO NU OR PA PC PD PE PG PI PN PO PR PT PU PV PZ RA RC RE RG RI RM RN RO SA SI SO
SP SR SS SU SV TA TE TN TO TP TR TS TV UD VA VB VC VE VI VR VT VV""".split())
def codice_valido(c):
    """Codice meccanografico plausibile: sigla di provincia reale + tipo + 6 caratteri con almeno 2 cifre."""
    if c.startswith("PROV-"): return c[5:] in PROV
    return bool(re.fullmatch(r"[A-Z]{4}[A-Z0-9]{6}", c)) and c[:2] in PROV and sum(ch.isdigit() for ch in c[4:]) >= 2

def lato(r, side):
    cod = r[side + "_cod_scuola"]
    if not codice_valido(cod): cod = ""
    prov = cod[5:] if cod.startswith("PROV-") else cod[:2]
    if cod.startswith("PROV-"): cod = ""
    cat = r[side + "_cod_comune"]
    a = anag.get(cod)
    # il comune letto nel PDF può essere un codice di classe di concorso (A026 ...): vale l'anagrafe;
    # senza anagrafe si tiene solo se è un comune della provincia di Napoli e la scuola è napoletana
    if a: cat = a[1]
    elif not (prov == "NA" and cat in comuni): cat = ""
    nome_com = comuni.get(cat) or (a[2] if a else "")
    return {"cod_scuola": "" if cod.startswith("PROV-") else cod, "scuola": a[0] if a else "", "prov": prov,
            "cod_comune": cat, "comune": nome_com}

grezze = list(csv.DictReader(open(src)))
# descrizione di ogni classe = testo più frequente per quel codice (almeno 3 volte): evita frammenti di altre colonne
desc = C.defaultdict(C.Counter)
for r in grezze:
    for k in ("classe_dest", "classe_tit"):
        if r[k + "_cod"] and len(r[k]) > len(r[k + "_cod"]) + 3: desc[r[k + "_cod"]][re.sub(r"\s+", " ", r[k]).strip()] += 1
desc = {c: re.sub(r"\b(?:[A-Z] ){2,}[A-Z]\b", lambda m: m.group(0).replace(" ", ""), t.most_common(1)[0][0])
        for c, t in desc.items() if t.most_common(1)[0][1] >= 3}
# codici senza descrizione nei bollettini della mobilità: descrizione presa dai bollettini delle nomine GPS
gps = C.defaultdict(C.Counter)
for r in csv.DictReader(open(os.path.join(TAB, "nomine_bollettini_gps.csv"))):
    if r["classe_cod"] and r["classe"].startswith(r["classe_cod"] + " - "): gps[r["classe_cod"]][r["classe"]] += 1
for c, t in gps.items():
    if c not in desc and t.most_common(1)[0][1] >= 3 and " " not in t.most_common(1)[0][0][7:9]:
        desc[c] = t.most_common(1)[0][0]
# aree di laboratorio ATA: nel PDF la colonna è contigua al cognome, descrizione fissata a mano
desc.update({"AR02": "AR02 - ELETTRONICA ED ELETTROTECNICA", "AR20": "AR20 - ALBERGHIERA", "ARR3": "ARR3 - MECCANICA (ALTRI LABORATORI)"})
# testo della precedenza solo se ricorre almeno 5 volte (formule standard del contratto)
prec = C.Counter(re.sub(r"\s+", " ", r["precedenza_testo"]).strip() for r in grezze)
ncod = C.Counter(r[k + "_cod"] for r in grezze for k in ("classe_dest", "classe_tit"))
righe = []
for r in grezze:
    for k in ("dest_cod_comune", "tit_cod_comune"):
        if not re.fullmatch(r"[A-Z]\d{3}", r[k]): r[k] = ""
    for k in ("classe_dest", "classe_tit"):
        # codice non riconosciuto (raro e senza descrizione) o codice catastale letto come classe
        if r[k + "_cod"] not in desc and (ncod[r[k + "_cod"]] < 3 or r[k + "_cod"] in comuni
                                       or r[k + "_cod"] in (r["dest_cod_comune"], r["tit_cod_comune"])):
            r[k + "_cod"] = ""
        r[k] = desc.get(r[k + "_cod"], r[k + "_cod"])
    pt = re.sub(r"\s+", " ", r["precedenza_testo"]).strip()
    pz = pt.replace(" ", "").upper()
    r["precedenza_testo"] = ("Prevista dal C.C.N.I." if "PREVISTADALC.C.N.I" in pz else
                             "Accantonamento comunicato sulla scuola" if pz.startswith("ACCANTONAMENTO") else
                             "Rientro nella scuola di precedente titolarità" if pz.startswith("RIENTRO") else pt if prec[pt] >= 5 else "")
    d, t = lato(r, "dest"), lato(r, "tit")
    mov = r["movimento"]; note = []
    accant = mov.startswith("ACCANTONAMENTO")
    if accant and r["fascia_eta"]:
        # riga di una persona che nel PDF ha assorbito la riga di un accantonamento vicino
        accant = False; mov = mov.replace("ACCANTONAMENTO", "TRASFERIMENTO"); note.append("riga vicina a un accantonamento: controllare")
    base = next((b for b in ("ACCANTONAMENTO", "PASSAGGIO DI CATTEDRA", "PASSAGGIO DI RUOLO", "TRASFERIMENTO") if mov.startswith(b)), "")
    ambito = next((a for a in ("INTERPROVINCIALE", "NEL COMUNE", "PROVINCIALE") if mov.endswith(a)), "")
    dedotto = False
    if not accant:
        if not base:
            ofile = ORD_FILE.get(r["ordine_file"])
            base = "PASSAGGIO DI RUOLO" if ofile and r["ordine_tit"] and r["ordine_tit"] != ofile else "TRASFERIMENTO"
            dedotto = True
        if not ambito:
            if r["tipo_bollettino"].startswith("uscita") or (d["prov"] and t["prov"] and d["prov"] != t["prov"]):
                ambito = "INTERPROVINCIALE"
            elif d["cod_comune"] and t["cod_comune"]:
                ambito = "NEL COMUNE" if d["cod_comune"] == t["cod_comune"] else "PROVINCIALE"
            dedotto = dedotto or bool(ambito)
    if not d["cod_scuola"] and not d["prov"]: note.append("sede di destinazione non letta")
    if not accant and not t["cod_scuola"] and not t["prov"]: note.append("sede di titolarità non letta")
    righe.append({
        "anno_scolastico": r["anno_scolastico"], "personale": r["personale"], "ordine_file": r["ordine_file"],
        "tipo_bollettino": r["tipo_bollettino"], "data_bollettino": r["data_bollettino"],
        "riga_tipo": "accantonamento" if accant else "movimento",
        "movimento": "ACCANTONAMENTO" if accant else (base + " " + ambito).strip(), "movimento_dedotto": "SI" if dedotto else "",
        "tipo_movimento": r["tipo_movimento"], "precedenza": r["precedenza"], "precedenza_testo": r["precedenza_testo"][:120],
        "punteggio": r["punteggio"], "classe_dest_cod": r["classe_dest_cod"], "classe_dest": r["classe_dest"],
        "dest_cod_scuola": d["cod_scuola"], "dest_scuola": d["scuola"], "dest_prov": d["prov"],
        "dest_cod_comune": d["cod_comune"], "dest_comune": d["comune"],
        "classe_tit_cod": r["classe_tit_cod"], "classe_tit": r["classe_tit"], "ordine_tit": r["ordine_tit"],
        "tit_cod_scuola": "" if accant else t["cod_scuola"], "tit_scuola": "" if accant else t["scuola"],
        "tit_prov": "" if accant else t["prov"], "tit_cod_comune": "" if accant else t["cod_comune"],
        "tit_comune": "" if accant else t["comune"], "tipologia_prima": r["tipologia_prima"],
        "fascia_eta": r["fascia_eta"], "controllo": "; ".join(note), "file_origine": r["file_origine"]})

def scrivi(nome, rows, campi=None):
    campi = campi or list(rows[0])
    with open(os.path.join(TAB, nome), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campi); w.writeheader(); w.writerows(rows)
    print(f"{nome}: {len(rows)} righe")

scrivi("mobilita_movimenti.csv", righe)
mov = [r for r in righe if r["riga_tipo"] == "movimento"]
K = ("anno_scolastico", "personale", "ordine_file")

def luogo(r, side):
    if r[side + "_prov"] and r[side + "_prov"] != "NA": return "", f"Fuori provincia ({r[side + '_prov']})"
    return r[side + "_cod_comune"], r[side + "_comune"]

# flussi comune -> comune
fl = C.Counter()
for r in mov:
    (ct, nt), (cd, nd) = luogo(r, "tit"), luogo(r, "dest")
    if not (nt or ct) or not (nd or cd): continue
    fl[tuple(r[k] for k in K) + (ct, nt, cd, nd, r["movimento"])] += 1
scrivi("mobilita_flussi_comuni.csv",
       [dict(zip(K + ("cod_comune_da", "comune_da", "cod_comune_a", "comune_a", "movimento", "n"), k + (v,))) for k, v in sorted(fl.items())])

# saldo per comune e per scuola (solo provincia di Napoli)
def saldo(chiave_dest, chiave_tit, extra):
    s = C.defaultdict(C.Counter)
    for r in righe:
        if r["riga_tipo"] == "accantonamento":
            if r["dest_prov"] == "NA" and r[chiave_dest]: s[tuple(r[k] for k in K) + (r[chiave_dest],)]["accantonamenti"] += 1
            continue
        a, b = r[chiave_dest], r[chiave_tit]
        if r["dest_prov"] != "NA": a = ""
        if r["tit_prov"] != "NA": b = ""
        g = tuple(r[k] for k in K)
        if a and a == b: s[g + (a,)]["interni"] += 1; continue
        if a: s[g + (a,)]["entrate"] += 1
        if b: s[g + (b,)]["uscite"] += 1
        if a and not r["tit_cod_scuola"] and r["tit_prov"] in ("", "NA"): s[g + (a,)]["entrate_origine_ignota"] += 1
    out = []
    for k, c in sorted(s.items()):
        out.append({**dict(zip(K, k[:3])), **extra(k[3]), "entrate": c["entrate"], "uscite": c["uscite"],
                    "saldo": c["entrate"] - c["uscite"], "interni": c["interni"], "accantonamenti": c["accantonamenti"]})
    return out
scrivi("mobilita_saldo_comune.csv", saldo("dest_cod_comune", "tit_cod_comune", lambda c: {"cod_comune": c, "comune": comuni.get(c, "")}))
scrivi("mobilita_saldo_scuola.csv", saldo("dest_cod_scuola", "tit_cod_scuola",
       lambda c: {"cod_scuola": c, "scuola": anag.get(c, ("", "", ""))[0], "comune": anag.get(c, ("", "", ""))[2]}))

# interprovinciale: entrate a Napoli da altre province, uscite da Napoli verso altre province
ip = C.Counter()
for r in mov:
    if r["dest_prov"] == "NA" and r["tit_prov"] and r["tit_prov"] != "NA": ip[tuple(r[k] for k in K) + ("entrata a Napoli", r["tit_prov"])] += 1
    if r["tit_prov"] == "NA" and r["dest_prov"] and r["dest_prov"] != "NA": ip[tuple(r[k] for k in K) + ("uscita da Napoli", r["dest_prov"])] += 1
scrivi("mobilita_interprovinciale.csv",
       [dict(zip(K + ("direzione", "provincia", "n"), k + (v,))) for k, v in sorted(ip.items())])

# fasce d'età
et = C.Counter(tuple(r[k] for k in K) + (r["tipo_bollettino"], r["movimento"], r["fascia_eta"] or "n.d.") for r in mov)
scrivi("mobilita_eta.csv", [dict(zip(K + ("tipo_bollettino", "movimento", "fascia_eta", "n"), k + (v,))) for k, v in sorted(et.items())])

# riepilogo per bollettino, con la qualità dell'estrazione
rp = C.defaultdict(C.Counter)
for r in righe:
    c = rp[tuple(r[k] for k in K) + (r["tipo_bollettino"], r["data_bollettino"], r["file_origine"])]
    c["righe"] += 1; c[r["riga_tipo"]] += 1
    if r["riga_tipo"] == "movimento":
        c["con_destinazione"] += bool(r["dest_cod_scuola"] or r["dest_prov"])
        c["con_titolarita"] += bool(r["tit_cod_scuola"] or r["tit_prov"])
        c["con_classe"] += bool(r["classe_dest_cod"])
        c["con_fascia_eta"] += bool(r["fascia_eta"])
        c["movimento_dedotto"] += r["movimento_dedotto"] == "SI"
scrivi("mobilita_riepilogo_per_bollettino.csv",
       [{**dict(zip(K + ("tipo_bollettino", "data_bollettino", "file_origine"), k)),
         **{f: c[f] for f in ("righe", "movimento", "accantonamento", "con_destinazione", "con_titolarita", "con_classe", "con_fascia_eta", "movimento_dedotto")}}
        for k, c in sorted(rp.items())])

# sedi ATA disponibili dopo la mobilità 2026/27
sedi = []
for r in csv.DictReader(open(sedi_src)):
    prof, scuola = r["profilo"], r["scuola"]
    if prof.startswith("DEI "):          # "DIRETTORE DEI SERVIZI ..." spezzato tra le colonne
        prof = "DSGA / FUNZIONARIO"; scuola = re.sub(r"\s*DIRETTORE\s*$", "", scuola)
    m = re.match(r"ASSISTENTE (AR\w\w)", prof)
    profilo = ("ASSISTENTE TECNICO" if m else prof)
    a = anag.get(r["cod_scuola"])
    sedi.append({"anno_scolastico": "2026/27", "cod_scuola": r["cod_scuola"], "scuola": a[0] if a else scuola,
                 "cod_comune": a[1] if a else "", "comune": a[2] if a else re.sub(r"(?<=\b\w) (?=\w\b)", "", r["comune"]).title(),
                 "profilo": profilo, "area_laboratorio": m.group(1) if m else "", "posti_disponibili": r["posti_disponibili"]})
scrivi("sedi_disponibili_ata_post_mobilita_2026-27.csv", sedi)
