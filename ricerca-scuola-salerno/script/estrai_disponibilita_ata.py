"""Disponibilità personale ATA 2026/27, AT Salerno (file senza dati personali).
Uso: python3 -I estrai_disponibilita_ata.py <cartella_pdf> <out.csv>"""
import pdfplumber, csv, re, sys, os
CODE = re.compile(r"SA[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}(?![A-Z0-9])")
FILES = [  # prefisso file, procedura, profilo (None = dal file), fase
    ("013", "supplenze t.d. (GPS/graduatorie ATA)", "AA", "convocazione unica"),
    ("014", "supplenze t.d. (GPS/graduatorie ATA)", "AT", "convocazione unica"),
    ("015", "supplenze t.d. (GPS/graduatorie ATA)", None, "convocazione unica"),
    ("016", "supplenze t.d. (GPS/graduatorie ATA)", "CS", "I convocazione"),
    ("019", "supplenze t.d. (GPS/graduatorie ATA)", "CS", "II convocazione"),
    ("022", "supplenze t.d. (GPS/graduatorie ATA)", "CS", "III convocazione"),
    ("010", "immissioni in ruolo", "AA", ""), ("011", "immissioni in ruolo", "AT", ""), ("012", "immissioni in ruolo", "CS", ""),
    ("031", "assegnazioni provvisorie provinciali", "AA", ""), ("032", "assegnazioni provvisorie provinciali", None, ""),
    ("033", "assegnazioni provvisorie provinciali", "AT", ""), ("034", "assegnazioni provvisorie provinciali", "CS", ""),
    ("035", "assegnazioni provvisorie provinciali", "DSGA", ""),
    ("027", "assegnazioni provvisorie interprovinciali", "AA", ""), ("028", "assegnazioni provvisorie interprovinciali", None, ""),
    ("029", "assegnazioni provvisorie interprovinciali", "AT", ""), ("030", "assegnazioni provvisorie interprovinciali", "CS", ""),
]
OUT = ["procedura","fase","profilo","area_at","cod_scuola","comune_testo","posti_31_08","posti_30_06","ore_part_time","posti","file"]
rows = []
base, out = sys.argv[1], sys.argv[2]
files = {f[:3]: f for f in os.listdir(base)}
for pre, proc, prof, fase in FILES:
    fn = files[pre]
    with pdfplumber.open(os.path.join(base, fn)) as pdf:
        cols = None
        for p in pdf.pages:
            ws = p.extract_words()
            h = {w["text"][:5]: (w["x0"] + w["x1"]) / 2 for w in ws if w["text"] in ("31/08/2027", "30/06/2027")}
            pt = [w for w in ws if w["text"] == "PART"]
            if pt: h["PART"] = (pt[0]["x0"] + pt[0]["x1"] + 30) / 2
            if h: cols = h
            for a in [w for w in ws if CODE.fullmatch(w["text"])]:
                line = sorted([w for w in ws if abs(w["top"] - a["top"]) < 4], key=lambda w: w["x0"])
                r = {c: "" for c in OUT}
                r.update(procedura=proc, fase=fase, cod_scuola=a["text"], file=fn[5:])
                r["comune_testo"] = " ".join(w["text"] for w in line if w["x1"] < a["x0"] and w["x0"] < 110)
                after = [w for w in line if w["x0"] > a["x1"]]
                if pre in ("010", "011", "012"): after = [w for w in after if w["x0"] > a["x1"] + 120]
                pr = prof
                tail = [w["text"] for w in after if re.fullmatch(r"OPAZAGR?|CUO|GUA|INF|AT|AR\d{2}|[A-Z]\d{2}", w["text"])]
                if pr is None: pr = next((t for t in tail if t in ("OPAZAGR", "OPAZAG", "CUO", "GUA", "INF")), "")
                r["profilo"] = {"OPAZAGR": "OPAZAG"}.get(pr, pr)
                r["area_at"] = next((t for t in tail if re.fullmatch(r"AR\d{2}", t)), "")
                for w in after:
                    t = w["text"]
                    if not re.fullmatch(r"\d+h?", t): continue
                    if t.endswith("h"): r["ore_part_time"] = t[:-1]; continue
                    if not cols: r["posti"] = t; continue
                    x = (w["x0"] + w["x1"]) / 2
                    k = min(cols, key=lambda c: abs(cols[c] - x))
                    if k == "31/08": r["posti_31_08"] = t
                    elif k == "30/06": r["posti_30_06"] = t
                    else: r["ore_part_time"] = t
                if not cols and not r["posti"]: continue
                rows.append(r)
    print(pre, fn, sum(1 for r in rows if r["file"] == fn[5:]), file=sys.stderr)
with open(out, "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=OUT); w.writeheader(); w.writerows(rows)
