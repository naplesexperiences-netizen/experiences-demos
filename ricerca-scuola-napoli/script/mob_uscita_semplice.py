"""Bollettino uscite interprovinciali I grado 2026/27 (formato a colonne larghe, senza data di nascita).
Legge le righe di pdftotext -layout; scarta i primi due campi (cognome, nome)."""
import csv, re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import mob_parse as M
src, out, date = sys.argv[1:4]
txt = subprocess.run(["pdftotext", "-layout", src, "-"], capture_output=True, text=True).stdout
meta = {"anno_scolastico": "2026/27", "personale": "docenti", "ordine_file": "secondaria I grado",
        "tipo_bollettino": "uscita interprovinciale", "data_bollettino": date, "file_origine": os.path.basename(src)}
FIELDS = list(meta) + M.FINAL
rows = []
for line in txt.split("\n"):
    t = re.split(r"\s{2,}", line.strip())
    k = next((i for i, x in enumerate(t) if x.startswith(("TRASFERIMENTO", "PASSAGGIO"))), None)
    if k is None or k < 1: continue
    t = t[k:]
    o = {f: "" for f in M.FINAL}
    o["movimento"] = re.sub(r"\s+[A-Z]{2}$", "", t[0])
    sc = [x for x in t if re.match(r"^[A-Z]{4}[A-Z0-9]{6} - ", x)]
    cat = [x for x in t if re.match(r"^[A-Z]\d{3} - ", x)]
    cl = [x for x in t if re.match(r"^[A-Z0-9]{2,4} - ", x) and x not in sc and x not in cat]
    for side, s, c in zip(("dest", "tit"), sc, cat):
        o[side + "_cod_scuola"] = s[:10]; o[side + "_cod_comune"] = c[:4]; o[side + "_testo"] = s
    for side, c in zip(("classe_dest", "classe_tit"), cl):
        o[side + "_cod"] = c.split(" - ")[0]; o[side] = c
    o["prov_tit"] = o["tit_cod_scuola"][:2]
    p = next((x for x in t if re.fullmatch(r"\d+,\d\d", x)), "")
    o["punteggio"] = p.replace(",", ".")
    pr = next((x for x in t if "C.C.N.I" in x or "Precedenza" in x), "")
    o["precedenza"] = "SI" if pr else ""; o["precedenza_testo"] = pr
    o["tipo_movimento"] = "A DOMANDA" if any("DOMANDA" in x for x in t) else "D'UFFICIO" if any("UFFICIO" in x for x in t) else ""
    o["ordine_tit"] = "SECONDARIA I GRADO" if any("I GRADO" in x for x in t) else ""
    o["tipologia_prima"] = next((x for x in t if x.startswith("TITOLARE")), "")
    rows.append({**meta, **o})
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
print(len(rows))
