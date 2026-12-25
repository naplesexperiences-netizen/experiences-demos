"""Estrae i bollettini della mobilità (docenti) dell'Ambito di Napoli.
Colonne ricavate dagli spazi verticali dei dati e riconosciute dal contenuto.
Scarta cognome, nome e data di nascita; tiene solo la fascia d'età quinquennale."""
import pdfplumber, re, sys, csv, collections as C
DOB = re.compile(r"\d{2}/\d{2}/(19|20)\d{2}")
SC = re.compile(r"^[A-Z]{2}[A-Z0-9]{8}\b")
CAT = re.compile(r"^[A-Z]\d{3} - ")
GAP = 9
OUT = ["classe_dest","movimento","scuola_dest","comune_dest","distretto_dest","precedenza","punteggio","tipo_movimento",
       "ordine_tit","prov_tit","classe_tit","scuola_tit","comune_tit","distretto_tit","tipologia_prima","fascia_eta"]
FINAL = ["classe_dest_cod","classe_dest","movimento","tipo_movimento","precedenza","precedenza_testo","punteggio",
         "dest_cod_scuola","dest_cod_comune","dest_testo","ordine_tit","prov_tit","classe_tit_cod","classe_tit",
         "tit_cod_scuola","tit_cod_comune","tit_testo","tipologia_prima","fascia_eta"]
SCODE = re.compile(r"\b([A-Z]{4}[A-Z0-9]{6})\b|PROVINCIA DI ([A-Z]{2})\b")
MOV = ["PASSAGGIO DI CATTEDRA INTERPROVINCIALE","PASSAGGIO DI CATTEDRA PROVINCIALE","PASSAGGIO DI RUOLO INTERPROVINCIALE",
       "PASSAGGIO DI RUOLO PROVINCIALE","TRASFERIMENTO INTERPROVINCIALE","TRASFERIMENTO PROVINCIALE","TRASFERIMENTO NEL COMUNE",
       "ACCANTONAMENTO"]
ORD = [("INFANZ","INFANZIA"),("PRIMARIA","PRIMARIA"),("PRIMO GRADO","SECONDARIA I GRADO"),("I GRADO","SECONDARIA I GRADO"),
       ("SECONDO GRADO","SECONDARIA II GRADO"),("II GRADO","SECONDARIA II GRADO"),("SUPERIORE","SECONDARIA II GRADO")]
def finalize(seq):
    o = {k: "" for k in FINAL}
    txt = {}
    for k, t in seq: txt.setdefault(k, []).append(t)
    full = " | ".join(t for k, t in seq if k not in ("altro", "dob", "vuota"))
    allt = " | ".join(t for k, t in seq if k != "dob")   # solo per cercare codici (scuola, comune): mai esportato
    # lettere spaziate nel PDF ("N A E E8AF01L"): ricompatta prima di cercare i codici
    allt = re.sub(r"\b(?:[A-Z0-9] ){2,}[A-Z0-9]\w*", lambda m: m.group(0).replace(" ", ""), allt)
    # codici spezzati su due righe ("NAEE8DW01 C-"): ricongiunge se insieme fanno 10 caratteri
    allt = re.sub(r"\b([A-Z]{4}[A-Z0-9]{2,5}) ([A-Z0-9]{1,4})\b",
                  lambda m: m.group(1) + m.group(2) if len(m.group(1) + m.group(2)) == 10 and re.search(r"\d", m.group(1)) else m.group(0), allt)
    flat = re.sub(r"\s+", "", full).upper()
    ents = []
    for m in SCODE.finditer(allt):
        if m.group(1) and not re.search(r"\d", m.group(1)): continue
        ents.append(m.group(1) or "PROV-" + m.group(2))
    cats = re.findall(r"\b([A-Z]\d{3}) - ", allt)
    ci = 0
    for side, e in zip(("dest", "tit"), ents[:2]):
        o[side+"_cod_scuola"] = e
        if not e.startswith("PROV-") and ci < len(cats): o[side+"_cod_comune"] = cats[ci]; ci += 1
    o["dest_testo"] = " ".join(txt.get("scuola", [""])[:1] + txt.get("comune", [""])[:1]).strip()
    o["tit_testo"] = " ".join(txt.get("scuola", ["",""])[1:2] + txt.get("comune", ["",""])[1:2]).strip()
    cl = txt.get("classe", [])
    if not cl:   # colonna della classe fusa con quella del cognome: prende il codice a inizio cella
        cl = [t for k, t in seq if k != "dob" and re.match(r"^[A-Z0-9]{2,4} - [A-Z]", t)][:1]
        cl = [cl[0][:cl[0].index(" - ") + 3]] if cl else []   # solo il codice: il resto della cella può contenere il cognome
    for k, t in zip(("classe_dest", "classe_tit"), cl[:2]):
        m = re.match(r"^([A-Z0-9]{2,4}) - ", t); o[k+"_cod"] = m.group(1) if m else ""; o[k] = t
    base = ("ACCANTONAMENTO" if "ACCANTONAMENTO" in flat else "PASSAGGIO DI CATTEDRA" if "PASSAGGIODICATTEDRA" in flat else "PASSAGGIO DI RUOLO" if "PASSAGGIODIRUOLO" in flat
            else "TRASFERIMENTO" if "TRASFERIMENT" in flat else "ACCANTONAMENTO" if "ACCANTONAMENTO" in flat else "")
    ambito = ("INTERPROVINCIALE" if "INTERPROVINCIALE" in flat else "NEL COMUNE" if "NELCOMUNE" in flat
              else "PROVINCIALE" if "PROVINCIALE" in flat else "")
    o["movimento"] = (base + " " + ambito).strip()
    o["tipo_movimento"] = ("A DOMANDA CONDIZIONATA" if "CONDIZIONATA" in flat else "D'UFFICIO" if "D'UFFICIO" in flat or "UFFICIO" in flat
                           else "A DOMANDA" if "DOMANDA" in flat else "")
    ot = re.sub(r"\s+", " ", " ".join(txt.get("ordine", []) + txt.get("tipo_movimento", []) + txt.get("punteggio", [])).upper())
    ot2 = ot.replace(" ", "")
    o["ordine_tit"] = next((v for k, v in ORD if k.replace(" ","") in ot2), "")
    pt = o["tit_cod_scuola"]
    o["prov_tit"] = pt[5:] if pt.startswith("PROV-") else pt[:2]
    pr = " ".join(txt.get("precedenza", []))
    o["precedenza"] = "SI" if pr.strip() else ""
    o["precedenza_testo"] = re.sub(r"\s+", " ", pr).strip()
    for t in txt.get("punteggio", []):
        m = re.match(r"^(\d+),(\d\d)", t)
        if m: o["punteggio"] = f"{m.group(1)}.{m.group(2)}"
    tp = " ".join(txt.get("tipologia", []))
    o["tipologia_prima"] = "TITOLARE SU PROVINCIA" if "PROVINCIA" in tp else "TITOLARE SU SCUOLA" if "SCUOLA" in tp else re.sub(r"\s+"," ",tp)[:60]
    return o
def kind(vals):
    v = [x for x in vals if x]
    if not v: return "vuota"
    def share(f): return sum(1 for x in v if f(x)) / len(v)
    if share(lambda x: DOB.fullmatch(x)) > .6: return "dob"
    if share(lambda x: SC.match(x) or x.startswith("PROVINCIA") or x.startswith("COMUNE DI")) > .5: return "scuola"
    if share(lambda x: CAT.match(x)) > .5: return "comune"
    if share(lambda x: re.fullmatch(r"\d{3}", x)) > .6: return "distretto"
    if share(lambda x: re.match(r"^\d+,\d\d", x)) > .5: return "punteggio"
    if share(lambda x: x.startswith(("TRASFERIMENT","PASSAGGIO","Accantonamento","ASSEGNAZ","RIENTRO","MOBILIT"))) > .5 and share(lambda x: "DOMANDA" in x or "UFFICIO" in x) < .3: return "movimento"
    if share(lambda x: "DOMANDA" in x or "UFFICIO" in x or "D'UFF" in x) > .5: return "tipo_movimento"
    if share(lambda x: x.startswith(("SCUOLA","ISTITUTO"))) > .6: return "ordine"
    if share(lambda x: re.fullmatch(r"[A-Z]{2}", x)) > .6: return "prov"
    if share(lambda x: re.match(r"^[A-Z0-9]{2,4} - ", x)) > .6: return "classe"
    if share(lambda x: x.startswith(("TITOLARE","SOPRANNUM","DOTAZIONE","IN ","DOCENTE","PERSONALE"))) > .5: return "tipologia"
    if share(lambda x: "C.C.N.I" in x or "Prevista" in x or "Precedenza" in x) > .3: return "precedenza"
    return "altro"
def columns(words, n_rows):
    bins = C.Counter()
    for w in words:
        for b in range(int(w["x0"]*2), int(w["x1"]*2)+1): bins[b] += 1
    lim = max(1, n_rows * 0.04)
    xs = sorted(bins); runs = []; cur = None
    for b in range(xs[0], xs[-1] + 2):
        occ = bins.get(b, 0) > lim
        if occ and cur is None: cur = b
        if not occ and cur is not None:
            runs.append([cur, b]); cur = None
    cols = []
    for r in runs:                       # fonde segmenti separati da meno di GAP mezzi-punti
        if cols and r[0] - cols[-1][1] < GAP: cols[-1][1] = r[1]
        else: cols.append(r)
    return [(a/2, b/2) for a, b in cols if b - a > 2]
def parse(src, year, writer, meta, stats=None, xtol=3, centered=False, anchor="dob"):
    n = 0
    with pdfplumber.open(src) as pdf:
        for p in pdf.pages:
            words = p.extract_words(x_tolerance=xtol)
            dobs = sorted([w for w in words if (m := DOB.search(w["text"])) and int(m.group(0)[-4:]) < 2010], key=lambda w: w["top"])
            if anchor == "classe": dobs = []
            has_dob = bool(dobs)
            if not dobs:   # formato senza data di nascita: ancora = codice classe sul margine sinistro seguito da "-"
                ws = sorted(words, key=lambda w: (round(w["top"]), w["x0"]))
                mx = min((w["x0"] for w in ws), default=0) + 6
                dobs = [w for k, w in enumerate(ws) if w["x0"] < mx and re.fullmatch(r"[A-Z0-9]{2,4}", w["text"])
                        and k + 1 < len(ws) and ws[k+1]["text"] == "-" and abs(ws[k+1]["top"] - w["top"]) < 2]
                dobs = sorted(dobs, key=lambda w: w["top"])
            if not dobs: continue
            if centered:
                mids = [(dobs[k]["top"] + dobs[k+1]["top"]) / 2 for k in range(len(dobs)-1)]
                tops = [dobs[0]["top"] - (mids[0] - dobs[0]["top"] if mids else 25)] + mids + [1e9]
            else:
                tops = [a["top"] - 3 for a in dobs] + [1e9]
            data = [w for w in words if w["top"] >= tops[0]]
            cols = columns(data, len(dobs))
            cells = [[[] for _ in cols] for _ in dobs]
            for w in data:
                i = max(k for k in range(len(dobs)) if w["top"] >= tops[k])
                c = (w["x0"] + w["x1"]) / 2
                j = min(range(len(cols)), key=lambda j: 0 if cols[j][0]-1 <= c <= cols[j][1]+1 else min(abs(c-cols[j][0]), abs(c-cols[j][1])))
                cells[i][j].append((round(w["top"]), w["x0"], w["text"]))
            txt = [[" ".join(t for *_, t in sorted(cl)) for cl in row] for row in cells]
            kinds = [kind([r[j] for r in txt]) for j in range(len(cols))]
            if stats is not None: stats[tuple(kinds)] += 1
            for i, row in enumerate(txt):
                o = finalize(list(zip(kinds, row)))
                m = DOB.search(dobs[i]["text"]) if has_dob else DOB.search("".join(row).replace(" ", ""))
                if m and int(m.group(0)[-4:]) < 2010:
                    age = year - int(m.group(0)[-4:]); o["fascia_eta"] = f"{age//5*5}-{age//5*5+4}"
                writer.writerow({**meta, **o}); n += 1
    return n
if __name__ == "__main__":
    w = csv.DictWriter(sys.stdout, fieldnames=FINAL); w.writeheader(); st = C.Counter()
    print(parse(sys.argv[1], int(sys.argv[2]), w, {}, st), file=sys.stderr)
    for k, c in st.most_common(4): print(c, k, file=sys.stderr)
