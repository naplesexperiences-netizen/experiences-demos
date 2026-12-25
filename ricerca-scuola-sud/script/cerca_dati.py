"""Dati compatti per il sito di ricerca del Sud (cerca/dati.json).
Legge le tabelle di ricerca-scuola-napoli, -salerno, -caserta, -sicilia, -calabria, -basilicata, -puglia, -molise, -abruzzo, -marche, -umbria, -lazio, -toscana, -emilia-romagna, -piemonte, -liguria, -veneto, -lombardia, -sardegna e l'anagrafe MIM (istituti di tutte le province).
righe (docenti): [indice anno, n. bollettino, classe, indice scuola, tipo, ore, indice tipo cattedra]
  tipo: g = fino al 30/06, a = fino al 31/08, s = spezzone, c = conferma continuità sostegno, o = non indicato.
ata: [indice scuola, profilo, procedura, indice fase, posti, scadenza]
  procedura: t = supplenze (turni t.d.), r = immissioni in ruolo, m = posti dopo la mobilità.
La provincia è la sigla iniziale del codice scuola.
Uso: python3 cerca_dati.py <anagrafe SCUANAGRAFESTAT nazionale .csv>"""
import csv, json, os, re, sys, collections as C
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
rd = lambda p: list(csv.DictReader(open(os.path.join(R, p), encoding="utf-8")))
NA, SA, CE = (f"ricerca-scuola-{p}/tabelle/" for p in ("napoli", "salerno", "caserta"))
gps, cont = rd(NA + "nomine_bollettini_gps.csv"), rd(NA + "nomine_continuita_sostegno.csv")
desc = C.defaultdict(C.Counter)
for r in gps + cont:
    if r["classe_cod"] and r["classe"].startswith(r["classe_cod"] + " - "):
        t = re.sub(r"\b(?:[A-Z] ){2,}[A-Z]\b", lambda m: m.group(0).replace(" ", ""), r["classe"])
        desc[r["classe_cod"]][re.sub(r"\s+", " ", t[len(r["classe_cod"]) + 3:]).strip()] += 1
DESC = {c: t.most_common(1)[0][0] for c, t in desc.items()}
DESC.update({"B005": "LABORATORIO DI LOGISTICA", "B009": "LABORATORI DI SCIENZE E TECNOLOGIE AERONAUTICHE"})
CL = lambda c: c in DESC or re.fullmatch(r"A[A-Z0-9]\d\d|B\d{3}", c or "") is not None
OK = re.compile(r"[A-Z]{4}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}")

scuole, si = [], {}
def sc(cod, nome, cat):
    if cod not in si: si[cod] = len(scuole); scuole.append([cod, nome, cat])
    elif not scuole[si[cod]][2] and cat: scuole[si[cod]][2] = cat
    return si[cod]
catt, ci = [], {}
def cattedra(z):
    z = z.replace(" ", "").upper()
    t = "Posto orario " if "ORARIO" in z else "Esterna " if "ESTERNA" in z else "Interna" if "INTERNA" in z else ""
    if t.endswith(" "): t += "diverso comune" if "DIVERSO" in z else "stesso comune" if "STESSO" in z else ""
    t = t.strip()
    if t not in ci: ci[t] = len(catt); catt.append(t)
    return ci[t]
TIPO = {"AL 30/06": "g", "AL 31/08": "a", "SPEZZONE": "s"}
docenti = []  # (anno, boll, classe, scuola, tipo, ore, catt)
for src, r in [("gps", r) for r in gps] + [("cont", r) for r in cont]:
    if not CL(r["classe_cod"]) or not OK.fullmatch(r["cod_scuola"]): continue
    tipo = "c" if src == "cont" else TIPO.get(r["contratto_norm"], "o")
    ore = int(float(r["ore"])) if r["ore"] and tipo == "s" else 0
    docenti.append((r["anno_scolastico"], int(r["n_documento"] or 0), r["classe_cod"],
                    sc(r["cod_scuola"], r["denominazione_ufficiale"] or r["scuola"], r["cod_catastale_comune"]), tipo, ore, cattedra(r["tipo_cattedra"])))
for p in (SA, CE):
    for r in rd(p + "nomine_supplenze_docenti_2026-27.csv"):
        if not CL(r["classe_cod"]) or not OK.fullmatch(r["cod_scuola"]): continue
        tipo = TIPO.get(r["contratto"], "o")
        ore = int(float(r["ore"])) if r["ore"] and tipo == "s" else 0
        docenti.append((r["anno_scolastico"], int(r["n_bollettino"] or 0), r["classe_cod"],
                        sc(r["cod_scuola"], r["denominazione_ufficiale"], r["cod_catastale"]), tipo, ore, cattedra(r["tipo_cattedra"])))
for SIC in ("ricerca-scuola-sicilia/tabelle/nomine_supplenze_docenti_2026-27.csv", "ricerca-scuola-calabria/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-basilicata/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-puglia/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-molise/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-abruzzo/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-marche/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-umbria/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-lazio/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-toscana/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-emilia-romagna/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-piemonte/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-liguria/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-veneto/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-lombardia/tabelle/nomine_supplenze_docenti_2026-27.csv",
            "ricerca-scuola-sardegna/tabelle/nomine_supplenze_docenti_2026-27.csv"):
    if not os.path.exists(os.path.join(R, SIC)): continue
    for r in rd(SIC):
        if not CL(r["classe_cod"]) or not OK.fullmatch(r["cod_scuola"]): continue
        if r.get("classe_desc") and r["classe_cod"] not in DESC: DESC[r["classe_cod"]] = r["classe_desc"]
        tipo = "c" if r["procedura"].startswith("conferma") else TIPO.get(r["contratto"], "o")
        ore = int(float(r["ore"])) if r["ore"] and tipo == "s" else 0
        docenti.append((r["anno_scolastico"], int(r["n_turno"] or 0), r["classe_cod"],
                        sc(r["cod_scuola"], r["denominazione_ufficiale"] or r["istituto"], r["cod_catastale"]), tipo, ore, cattedra(r["tipo_cattedra"])))
anni = sorted({d[0] for d in docenti})
righe = [[anni.index(d[0]), *d[1:]] for d in docenti]

# ATA
fasi, fi = [], {}
def fase(t):
    if t not in fi: fi[t] = len(fasi); fasi.append(t)
    return fi[t]
PROF = {"COLLABORATORE SCOLASTICO": "CS", "ASSISTENTE AMMINISTRATIVO": "AA", "ASSISTENTE TECNICO": "AT", "DSGA / FUNZIONARIO": "DSGA", "GUARDAROBIERE": "GUA"}
ata = []
for r in rd(NA + "sedi_disponibili_ata_post_mobilita_2026-27.csv"):
    if not OK.fullmatch(r["cod_scuola"]): continue
    ata.append([sc(r["cod_scuola"], r["scuola"], r["cod_comune"]), PROF.get(r["profilo"], r["profilo"]), "m", fase("dopo la mobilità 2026"), int(r["posti_disponibili"]), ""])
num = lambda s: float(s) if s else 0
for r in rd(SA + "disponibilita_ata_2026-27.csv"):
    proc = "t" if r["procedura"].startswith("supplenze") else "r" if r["procedura"].startswith("immissioni") else None
    if not proc or not OK.fullmatch(r["cod_scuola"]): continue
    p31, p30 = num(r["posti_31_08"]), num(r["posti_30_06"])
    n = p31 + p30 or num(r["posti"]) or 1
    scad = "31/08" if p31 and not p30 else "30/06" if p30 and not p31 else ""
    ata.append([sc(r["cod_scuola"], r["denominazione_ufficiale"], r["cod_catastale"]), r["profilo"], proc,
                fase(r["fase"] or ("immissioni in ruolo" if proc == "r" else "")), round(n, 1), scad])
for r in rd(CE + "disponibilita_ata_2026-27.csv"):
    proc = {"supplenze t.d.": "t", "immissioni in ruolo": "r", "disponibilità dopo la mobilità": "m"}.get(r["procedura"])
    if not proc or not r["profilo"] or not OK.fullmatch(r["cod_scuola"]): continue
    f = r["fase"]
    m = re.match(r"(\d{4})-(\d\d)-(\d\d) ?(.*)", f)
    if m: f = f"{m[4] or ('immissioni in ruolo' if proc == 'r' else 'dopo la mobilità')} del {int(m[3])}/{int(m[2])}".strip()
    ata.append([sc(r["cod_scuola"], r["denominazione_ufficiale"], r["cod_catastale"]), r["profilo"], proc, fase(f), num(r["posti"]) or 1, r["scadenza"]])
# altre regioni: primo elenco di disponibilità (o di nomine) per provincia, procedura e profilo (vedi tabelle/posti_ata_altre_regioni_2026-27.csv)
ataprov = {}
for r in rd(os.path.join(os.path.dirname(__file__), "..", "tabelle", "posti_ata_altre_regioni_2026-27.csv")):
    if not OK.fullmatch(r["cod_scuola"]) or not r["comune"]: continue
    d = r["data"]; lab = {"t": f"supplenze, elenco del {int(d[8:])}/{int(d[5:7])}", "r": "immissioni in ruolo", "m": "dopo la mobilità"}[r["procedura"]]
    ata.append([sc(r["cod_scuola"], r["denominazione_ufficiale"], r["cod_catastale"]), r["profilo"], r["procedura"], fase(lab), int(r["posti"]), r["scadenza"]])
    ataprov.setdefault(r["provincia"], {}).setdefault(r["procedura"], d)

# anagrafe: istituti per comune in tutte le province (per AV e BN è l'unico dato)
ist = C.defaultdict(lambda: [None, None, C.Counter()])
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    pv = r["PROVINCIA"]
    if pv not in ("NAPOLI", "SALERNO", "CASERTA", "AVELLINO", "BENEVENTO", "AGRIGENTO", "CALTANISSETTA", "CATANIA", "ENNA", "MESSINA", "PALERMO", "RAGUSA", "SIRACUSA", "TRAPANI",
                  "COSENZA", "CATANZARO", "CROTONE", "REGGIO CALABRIA", "VIBO VALENTIA", "POTENZA", "MATERA",
                  "BARI", "BARLETTA-ANDRIA-TRANI", "BRINDISI", "FOGGIA", "LECCE", "TARANTO", "CAMPOBASSO", "ISERNIA",
                  "CHIETI", "L'AQUILA", "PESCARA", "TERAMO", "ANCONA", "ASCOLI PICENO", "FERMO", "MACERATA", "PESARO E URBINO", "PERUGIA", "TERNI", "FROSINONE", "LATINA", "RIETI", "ROMA", "VITERBO", "AREZZO", "FIRENZE", "GROSSETO", "LIVORNO", "LUCCA", "MASSA-CARRARA", "PISA", "PISTOIA", "PRATO", "SIENA", "BOLOGNA", "FERRARA", "FORLI'-CESENA", "MODENA", "PARMA", "PIACENZA", "RAVENNA", "REGGIO EMILIA", "RIMINI", "ALESSANDRIA", "ASTI", "BIELLA", "CUNEO", "NOVARA", "TORINO", "VERBANO-CUSIO-OSSOLA", "VERCELLI", "GENOVA", "IMPERIA", "LA SPEZIA", "SAVONA", "BELLUNO", "PADOVA", "ROVIGO", "TREVISO", "VENEZIA", "VERONA", "VICENZA", "BERGAMO", "BRESCIA", "COMO", "CREMONA", "LECCO", "LODI", "MANTOVA", "MILANO", "MONZA E DELLA BRIANZA", "PAVIA", "SONDRIO", "VARESE", "CAGLIARI", "MEDIO CAMPIDANO", "SULCIS IGLESIENTE", "SASSARI", "GALLURA NORD-EST SARDEGNA", "NUORO", "OGLIASTRA", "ORISTANO", "GORIZIA", "PORDENONE", "TRIESTE", "UDINE"): continue
    k = r["CODICEISTITUTORIFERIMENTO"]; x = ist[k]
    x[0] = r["DENOMINAZIONEISTITUTORIFERIMENTO"]
    if r["CODICESCUOLA"] == k or not x[1]: x[1] = r["CODICECOMUNESCUOLA"]
    x[2][r["DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA"]] += 1
anag = [[k, v[0], v[1], sum(v[2].values())] for k, v in sorted(ist.items())]

used = {d[2] for d in docenti}
classi = {c: DESC.get(c, "") for c in sorted(used)}
# posti docenti scoperti: ultimo elenco di disponibilità meno le nomine pubblicate da quella data (vedi tabelle/)
vuoti, vprov = [], {}
for r in rd(os.path.join(os.path.dirname(__file__), "..", "tabelle", "posti_scoperti_docenti_2026-27.csv")):
    p = r["provincia"]; m = vprov.setdefault(p, {"d": r["data_elenco"], "b": r["ultimo_bollettino_letto"], "u": set()})
    m["d"] = max(m["d"], r["data_elenco"]); m["u"].add(r["url"])
    n = int(r["scoperti_stimati"])
    if n: vuoti.append([sc(r["cod_scuola"], r["denominazione_ufficiale"], r["cod_catastale"]), r["classe_cod"], n, int(r["posti_in_elenco"]), r["data_elenco"], 1 if r["stato"].startswith("scoperto") else 0])
for m in vprov.values(): m["u"] = sorted(u for u in m["u"] if u.startswith("http"))[:4]

out = {"anni": anni, "classi": classi, "scuole": scuole, "cattedre": catt, "righe": righe, "fasi": fasi, "ata": ata, "istituti": anag, "vuoti": vuoti, "vprov": vprov, "ataprov": ataprov}
json.dump(out, open(os.path.join(R, "ricerca-scuola-sud", "cerca", "dati.json"), "w"), ensure_ascii=False, separators=(",", ":"))
pv = lambda i: scuole[i][0][:2]
print(len(righe), C.Counter(pv(r[3]) for r in righe), len(ata), C.Counter((pv(a[0]), a[2]) for a in ata), len(anag), C.Counter(a[0][:2] for a in anag))
print("senza descrizione:", [c for c, t in classi.items() if not t])
