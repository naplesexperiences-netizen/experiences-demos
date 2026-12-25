"""Dati compatti per il sito di ricerca (cerca/): una riga per nomina da GPS/GAE e per conferma di continuità sul sostegno.
righe: [indice anno, n. bollettino, codice classe, indice scuola, tipo, ore, indice tipo cattedra]
tipo: g = fino al 30/06, a = fino al 31/08, s = spezzone, c = conferma continuità sostegno, o = contratto non indicato."""
import csv, json, os, re, collections as C
B = os.path.join(os.path.dirname(__file__), "..")
rd = lambda n: list(csv.DictReader(open(os.path.join(B, "tabelle", n))))
gps, cont = rd("nomine_bollettini_gps.csv"), rd("nomine_continuita_sostegno.csv")
desc = C.defaultdict(C.Counter)
for r in gps + cont:
    if r["classe_cod"] and r["classe"].startswith(r["classe_cod"] + " - "):
        t = re.sub(r"\b(?:[A-Z] ){2,}[A-Z]\b", lambda m: m.group(0).replace(" ", ""), r["classe"])
        desc[r["classe_cod"]][re.sub(r"\s+", " ", t[len(r["classe_cod"]) + 3:]).strip()] += 1
classi = {c: t.most_common(1)[0][0] for c, t in desc.items()}
anni = sorted({r["anno_scolastico"] for r in gps + cont})
scuole, si = [], {}
catt, ci = [], {}
righe = []
TIPO = {"AL 30/06": "g", "AL 31/08": "a", "SPEZZONE": "s"}
for src, r in [("gps", r) for r in gps] + [("cont", r) for r in cont]:
    if not r["classe_cod"] or not r["cod_scuola"] or r["classe_cod"] not in classi: continue
    k = r["cod_scuola"]
    if k not in si:
        si[k] = len(scuole); scuole.append([k, r["denominazione_ufficiale"] or r["scuola"], r["cod_catastale_comune"]])
    z = r["tipo_cattedra"].replace(" ", "").upper()
    t = ("Posto orario " if "ORARIO" in z else "Esterna " if "ESTERNA" in z else "Interna" if "INTERNA" in z else "")
    if t.endswith(" "): t += "diverso comune" if "DIVERSO" in z else "stesso comune" if "STESSO" in z else ""
    t = t.strip()
    if t not in ci: ci[t] = len(catt); catt.append(t)
    tipo = "c" if src == "cont" else TIPO.get(r["contratto_norm"], "o")
    ore = int(float(r["ore"])) if r["ore"] and tipo == "s" else 0
    righe.append([anni.index(r["anno_scolastico"]), int(r["n_documento"] or 0), r["classe_cod"], si[k], tipo, ore, ci[t]])
classi = {c: classi.get(c, "") for c in sorted({x[2] for x in righe})}
out = {"anni": anni, "classi": classi, "scuole": scuole, "cattedre": catt, "righe": righe}
json.dump(out, open(os.path.join(B, "cerca", "dati.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(righe), len(scuole), len(classi), C.Counter(x[4] for x in righe))
