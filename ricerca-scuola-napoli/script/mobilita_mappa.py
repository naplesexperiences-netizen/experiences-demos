"""Aggiunge a mappa/dati.json la chiave "mob": entrate e uscite della mobilità di ruolo per comune.

Uso: python3 mobilita_mappa.py   (dopo mobilita_tabelle.py)
Struttura: mob[anno][personale][cod_catastale] = {e, u, s, i, acc, da: [[luogo, n]], a: [[luogo, n]], scuole: [[cod, nome, e, u]]}
e "fuori"[anno][personale] = {"in": n, "out": n}.
"""
import csv, json, os, collections as C

BASE = os.path.join(os.path.dirname(__file__), "..")
TAB = os.path.join(BASE, "tabelle")
rd = lambda n: list(csv.DictReader(open(os.path.join(TAB, n))))

cat_scuola = {}
for r in sorted(rd("anagrafe_scuole_napoli_2021-2027.csv"), key=lambda r: r["ANNOSCOLASTICO"]):
    cat_scuola[r["CODICESCUOLA"]] = r["CODICECOMUNESCUOLA"]

mob = C.defaultdict(lambda: C.defaultdict(dict))
for r in rd("mobilita_saldo_comune.csv"):
    if not r["cod_comune"]: continue
    d = mob[r["anno_scolastico"]][r["personale"]].setdefault(r["cod_comune"], {"e": 0, "u": 0, "s": 0, "i": 0, "acc": 0})
    for k, c in (("e", "entrate"), ("u", "uscite"), ("s", "saldo"), ("i", "interni"), ("acc", "accantonamenti")):
        d[k] += int(r[c])

da, a = C.defaultdict(C.Counter), C.defaultdict(C.Counter)
for r in rd("mobilita_flussi_comuni.csv"):
    k = (r["anno_scolastico"], r["personale"])
    if r["cod_comune_da"] == r["cod_comune_a"] and r["cod_comune_da"]: continue
    n = int(r["n"])
    if r["cod_comune_a"]: da[k + (r["cod_comune_a"],)][r["comune_da"]] += n
    if r["cod_comune_da"]: a[k + (r["cod_comune_da"],)][r["comune_a"]] += n

sc = C.defaultdict(list)
for r in rd("mobilita_saldo_scuola.csv"):
    cat = cat_scuola.get(r["cod_scuola"])
    if cat and (int(r["entrate"]) or int(r["uscite"])):
        sc[(r["anno_scolastico"], r["personale"], cat)].append([r["cod_scuola"], r["scuola"], int(r["entrate"]), int(r["uscite"])])

for anno, P in mob.items():
    for pers, comuni in P.items():
        for cat, d in comuni.items():
            k = (anno, pers, cat)
            d["da"] = da[k].most_common(6); d["a"] = a[k].most_common(6)
            d["scuole"] = sorted(sc[k], key=lambda x: -(x[2] + x[3]))[:40]

fuori = C.defaultdict(dict)
for r in rd("mobilita_interprovinciale.csv"):
    f = fuori[r["anno_scolastico"]].setdefault(r["personale"], {"in": 0, "out": 0})
    f["in" if r["direzione"].startswith("entrata") else "out"] += int(r["n"])

p = os.path.join(BASE, "mappa", "dati.json")
D = json.load(open(p))
D["mob"] = mob; D["mob_fuori"] = fuori
json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print({a: {k: len(v) for k, v in P.items()} for a, P in mob.items()}, dict(fuori))
