"""Report SIDI delle disponibilità per supplenze (pubblicato dall'AT con ogni bollettino).
Uso: python3 -I estrai_report_disponibilita.py <sigla> <out.csv> <report1.pdf> [<report2.pdf> ...]
La data del report si legge dal nome del file (…-AAAAMMGG.pdf). Nessun dato personale."""
import pdfplumber, csv, re, sys, os
sig, out, files = sys.argv[1], sys.argv[2], sys.argv[3:]
CODE = re.compile(sig + r"[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}")
OUT = ["data_report","cod_scuola","cod_istituto","tipologia","classe_cod","posti_interni_31_08","posti_interni_30_06",
       "coe_31_08","coe_30_06","posti_orario_30_06","spezzoni_n","spezzoni_ore"]
def k(h): return re.sub(r"\s+", " ", (h or "").replace("\n", " ")).lower()
def f(x):
    try: return float((x or "0").replace(",", "."))
    except ValueError: return 0.0
rows = []
for fn in files:
    d = re.search(r"(\d{8})", os.path.basename(fn)).group(1); d = f"{d[:4]}-{d[4:6]}-{d[6:]}"
    hdr = None
    with pdfplumber.open(fn) as pdf:
        for p in pdf.pages:
            for t in p.extract_tables():
                for r in t:
                    if any("codice scuola" in k(c) for c in r): hdr = [k(c) for c in r]; continue
                    if not hdr or len(r) != len(hdr): continue
                    v = dict(zip(hdr, [(c or "").replace("\n", " ").strip() for c in r]))
                    cod = v.get("codice scuola", "")
                    if not CODE.fullmatch(cod): continue
                    g = lambda *keys: [val for h, val in v.items() if all(x in h for x in keys)]
                    ins = next(iter(g("insegna")), "")
                    sp_ore, sp_n = 0.0, 0.0
                    ore_cols = [h for h in hdr if "ore per" in h]
                    for h in ore_cols:   # ogni colonna "ore per spezzone" è seguita dal "numero spezzoni"
                        j = hdr.index(h)
                        n = f(r[j + 1]) if j + 1 < len(r) else 0
                        sp_ore += f(v[h]) * n; sp_n += n
                    s = lambda vals: sum(f(x) for x in vals)
                    rows.append({"data_report": d, "cod_scuola": cod, "cod_istituto": next(iter(g("istituto")), ""),
                                 "tipologia": next(iter(g("tipologia")), ""), "classe_cod": ins.split(" ")[0],
                                 "posti_interni_31_08": s(g("posti interni", "31-08")), "posti_interni_30_06": s(g("posti interni", "30-06")),
                                 "coe_31_08": s(g("cattedre orario", "31-08")), "coe_30_06": s(g("cattedre orario", "30-06")),
                                 "posti_orario_30_06": s([v[h] for h in hdr if h.startswith("posti orario")]),
                                 "spezzoni_n": sp_n, "spezzoni_ore": sp_ore})
    print(os.path.basename(fn), sum(1 for r in rows if r["data_report"] == d), file=sys.stderr)
for r in rows:
    for c in OUT[5:]: r[c] = int(r[c]) if float(r[c]).is_integer() else round(r[c], 1)
with open(out, "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=OUT); w.writeheader(); w.writerows(rows)
