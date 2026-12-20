"""Test: scuole con supplenze di informatica (A041 teoria, B016 laboratorio) e movimenti di ruolo, per scuola.
Scrive analisi/informatica_per_scuola.csv."""
import csv, os, collections as C
B = os.path.join(os.path.dirname(__file__), "..")
CL = ("A041", "B016")
anag = {}
for r in sorted(csv.DictReader(open(f"{B}/tabelle/anagrafe_scuole_napoli_2021-2027.csv")), key=lambda r: r["ANNOSCOLASTICO"]):
    anag[r["CODICESCUOLA"]] = (r["DENOMINAZIONESCUOLA"], r["DESCRIZIONECOMUNE"].title())
S = C.defaultdict(C.Counter)
for r in csv.DictReader(open(f"{B}/tabelle/nomine_bollettini_gps.csv")):
    if r["classe_cod"] not in CL: continue
    s = S[(r["cod_scuola"], r["classe_cod"])]
    y = r["anno_scolastico"][:4]
    s["anni_" + y] += 1
    if y == "2026":
        k = {"AL 31/08": "intere_31_08", "AL 30/06": "intere_30_06", "SPEZZONE": "spezzoni"}.get(r["contratto_norm"], "altro")
        s[k] += 1
        if k == "spezzoni": s["ore_spezzoni"] += int(float(r["ore"] or 0))
for r in csv.DictReader(open(f"{B}/tabelle/mobilita_movimenti.csv")):
    if r["riga_tipo"] != "movimento" or r["anno_scolastico"] != "2026/27": continue
    if r["classe_dest_cod"] in CL and r["dest_cod_scuola"] and r["dest_cod_scuola"] != r["tit_cod_scuola"]:
        S[(r["dest_cod_scuola"], r["classe_dest_cod"])]["ruolo_entrati_2026"] += 1
    if r["classe_tit_cod"] in CL and r["tit_cod_scuola"] and r["dest_cod_scuola"] != r["tit_cod_scuola"]:
        S[(r["tit_cod_scuola"], r["classe_tit_cod"])]["ruolo_usciti_2026"] += 1
rows = []
for (cod, cl), c in S.items():
    if not cod.startswith("NA"): continue
    nome, com = anag.get(cod, ("", ""))
    anni = sum(1 for y in ("2022", "2024", "2025", "2026") if c["anni_" + y])
    rows.append({"cod_scuola": cod, "scuola": nome, "comune": com, "classe": cl,
                 "supplenze_2026_27": c["intere_31_08"] + c["intere_30_06"] + c["spezzoni"],
                 "cattedre_intere_al_30_06": c["intere_30_06"], "cattedre_intere_al_31_08": c["intere_31_08"],
                 "spezzoni": c["spezzoni"], "ore_spezzoni": c["ore_spezzoni"],
                 "supplenze_2022_23": c["anni_2022"], "supplenze_2024_25": c["anni_2024"], "supplenze_2025_26": c["anni_2025"],
                 "anni_con_supplenze_su_4": anni,
                 "ruolo_entrati_mobilita_2026": c["ruolo_entrati_2026"], "ruolo_usciti_mobilita_2026": c["ruolo_usciti_2026"]})
rows.sort(key=lambda r: (-r["supplenze_2026_27"], -r["anni_con_supplenze_su_4"], r["cod_scuola"]))
with open(f"{B}/analisi/informatica_per_scuola.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows))
