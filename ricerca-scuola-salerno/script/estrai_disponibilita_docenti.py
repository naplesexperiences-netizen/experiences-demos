"""Disponibilità docenti 2026/27 (quadro per utilizzazioni e assegnazioni provvisorie, AT Salerno).
Uso: python3 -I estrai_disponibilita_docenti.py <cartella_zip_estratti> <out.csv>
I file non contengono dati personali: solo scuole, classi di concorso, posti e ore."""
import pdfplumber, csv, re, sys, os, glob
CODE = re.compile(r"SA[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}(?![A-Z0-9])")
OUT = ["ordine","tipo_posto","classe_cod","cod_scuola","scuola_testo","comune_testo","sezione","posti","ore",
       "cattedre_interne","ore_cattedra_esterna","nota","file"]
def num(s):
    s = (s or "").replace(",", ".")
    m = re.search(r"\d+(?:\.\d+)?", s)
    return m.group(0) if m else ""
rows = []
def add(**k):
    k["file"] = k.get("file", "").encode("utf-8", "replace").decode("utf-8").replace("\ufffd", "a").replace("?", "a")
    rows.append({c: k.get(c, "") for c in OUT})
def tables(f):
    with pdfplumber.open(f) as pdf:
        for p in pdf.pages:
            for t in p.extract_tables():
                for r in t: yield [(c or "").replace("\n", " ").strip() for c in r]
def codecell(r):
    for i, c in enumerate(r):
        m = CODE.match(c)
        if m: return i, m.group(0)
    return None, None

def infanzia_primaria(f, ordine, tipo):
    hdr = None
    for r in tables(f):
        if any("MECCANOGRAF" in c.upper() for c in r): hdr = r; continue
        i, cod = codecell(r)
        if cod is None or hdr is None: continue
        if len(r) >= 9:   # primaria comune (AN) e inglese (IL)
            pairs = [("COMUNE", r[4], r[5]), ("LINGUA INGLESE", r[7], r[8])]
        else:
            pairs = [(tipo, r[4], r[5])]
        for tp, po, ore in pairs:
            if not (po or ore): continue
            nota = " ".join(x for x in ["31/08" if re.search(r"31\s*AGOSTO", po + ore, re.I) else "",
                                        "part time" if re.search(r"\bPT\b", po + ore) else ""] if x)
            add(ordine=ordine, tipo_posto=tp, cod_scuola=cod, comune_testo=r[1], sezione="organico di fatto",
                posti=num(po), ore=num(ore), nota=nota, file=os.path.basename(f))

def secondo_grado_classi(f):
    for r in tables(f):
        i, cod = codecell(r)
        if cod is None or len(r) < 9: continue
        m = re.match(r"([A-Z][A-Z0-9]{3})-", r[5])
        add(ordine="II grado", tipo_posto="COMUNE" if r[4] == "NORMALE" else r[4], classe_cod=m.group(1) if m else "",
            cod_scuola=cod, comune_testo=r[3], sezione="cattedre e ore residue", ore=num(r[6]),
            cattedre_interne=num(r[7]), ore_cattedra_esterna=num(r[8]), file=os.path.basename(f))

def secondo_grado_sostegno(f):
    with pdfplumber.open(f) as pdf:
        for p in pdf.pages:
            ws = p.extract_words()
            anc = [w for w in ws if re.fullmatch(r"\d+", w["text"]) and w["x0"] < 50 and w["top"] > 85]
            lines = {id(a): [] for a in anc}
            for w in ws:
                a = min(anc, key=lambda a: abs(a["top"] - w["top"]), default=None)
                if a is not None and abs(a["top"] - w["top"]) < 6: lines[id(a)].append(w)
            for lw in lines.values():
                lw.sort(key=lambda w: w["x0"])
                name = " ".join(w["text"] for w in lw if 50 < w["x0"] < 185)
                com = " ".join(w["text"] for w in lw if 185 <= w["x0"] < 245 and not re.match(r"[\d,]+$", w["text"]))
                tp = " ".join(w["text"] for w in lw if 465 < w["x1"] <= 515)
                to = " ".join(w["text"] for w in lw if 515 < w["x1"] <= 575)
                add(ordine="II grado", tipo_posto="SOSTEGNO", classe_cod="ADSS", scuola_testo=name, comune_testo=com,
                    sezione="organico di fatto (totale)", posti=num(tp), ore=num(to), file=os.path.basename(f))

def primo_grado(f):
    base = os.path.basename(f)
    m = re.match(r"(A[A-Z0-9]{3})", base)
    classe = m.group(1) if m else ""
    sez = "organico di diritto"
    for r in tables(f):
        j = " ".join(r).upper()
        if "CLASSE DI CONCORSO" in j and not CODE.search(j):
            mm = re.search(r"CLASSE DI CONCORSO (A[A-Z0-9]{3})", j)
            if mm and not classe: classe = mm.group(1)
            continue
        if not CODE.search(j):
            if "PART TIME" in j: sez = "da part time"
            elif "OTTIMIZZ" in j: sez = "da ottimizzazioni"
            elif "ODF" in j or "O.D.F" in j: sez = "posti da organico di fatto"
            elif "DIRITTO" in j: sez = "organico di diritto"
            elif "RESIDUE INIZIALI" in j: sez = "ore residue iniziali"
            continue
        codes = sorted(set(CODE.findall(j)))
        if len(codes) > 1: continue   # cella unita su più scuole: non attribuibile con certezza
        i, cod = codecell(r)
        if cod is None:
            cod = codes[0]; i = next(k for k, c in enumerate(r) if cod in c)
        vals = [c for k, c in enumerate(r) if k != i and re.fullmatch(r"\d+(?:[.,]\d+)?", c)]
        cl = classe
        if base.startswith("MUSICALI"):
            cl = next((c for c in r if re.fullmatch(r"A[A-Z]56", c)), "")
        if base.startswith("ADMM"): cl = "ADMM"
        if base.startswith("ADMM SOSTEGNO"):
            add(ordine="I grado", tipo_posto="SOSTEGNO", classe_cod="ADMM", cod_scuola=cod, sezione="organico di fatto",
                posti=num(r[3]), ore=num(r[4]), nota=("sopraggiunte: " + r[5]) if len(r) > 5 and r[5] else "", file=base)
            continue
        if not vals: continue
        if "posti" in sez:
            add(ordine="I grado", tipo_posto="COMUNE", classe_cod=cl, cod_scuola=cod, sezione=sez, posti=num(vals[0]), file=base)
        else:
            add(ordine="I grado", tipo_posto="SOSTEGNO" if cl == "ADMM" else "COMUNE", classe_cod=cl, cod_scuola=cod,
                sezione=sez, ore=num(vals[-1]), file=base)

def a023(f):
    for r in tables(f):
        i, cod = codecell(r)
        if cod is None: continue
        add(ordine="I grado", tipo_posto="COMUNE", classe_cod=r[4], cod_scuola=cod, sezione="residuali da immissioni in ruolo",
            cattedre_interne=num(r[-1]), file=os.path.basename(f))

d = sys.argv[1]
for f in sorted(glob.glob(os.path.join(d, "*", "*.pdf"))):
    b = os.path.basename(f).upper()
    if "INFANZIA POSTO COMUNE" in b: infanzia_primaria(f, "infanzia", "COMUNE")
    elif "INFANZIA POSTO SOSTEGNO" in b: infanzia_primaria(f, "infanzia", "SOSTEGNO")
    elif "PRIMARIA POSTO SOSTEGNO" in b: infanzia_primaria(f, "primaria", "SOSTEGNO")
    elif "PRIMARIA POSTO COMUNE" in b: infanzia_primaria(f, "primaria", "COMUNE")
    elif "PRIMARIA EDUCAZIONE MOTORIA" in b: continue  # codici scuola troncati nel file: vedi README
    elif "CLASSE DI CONCORSO II GRADO" in b: secondo_grado_classi(f)
    elif "SOSTEGNO II GRADO" in b: secondo_grado_sostegno(f)
    elif b.startswith("A023"): a023(f)
    elif "_I_GRADO" in f.upper(): primo_grado(f)
    else: continue
    print(os.path.basename(f), len(rows), file=sys.stderr)
with open(sys.argv[2], "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=OUT); w.writeheader(); w.writerows(rows)
