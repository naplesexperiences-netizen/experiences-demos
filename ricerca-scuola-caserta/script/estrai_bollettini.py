"""Nomine dai bollettini supplenze dell'AT di Caserta (tabelle SIDI con righe di griglia).
Uso: python3 -I estrai_bollettini.py <cartella_pdf> <out.csv>
Prende le colonne per nome d'intestazione e legge solo quelle a vocabolario controllato:
cognome, nome e data di nascita non vengono mai letti."""
import pdfplumber, csv, re, sys, os
BOLL = ["20260831","20260921","20261012","20261021","20261109","20261118","20261127","20261207","20261217"]
CODE = re.compile(r"CE[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}")
FIELDS = ["anno_scolastico","n_bollettino","data_bollettino","classe_cod","sostegno","tipo_grad","fascia","posizione","punteggio",
          "cod_scuola","contratto","ore","tipo_cattedra","tipo_posto"]
WANT = {"classe": "classe di concorso", "grad": "tipo graduatoria", "fascia": "fascia", "pos": "posizione", "punt": "punteggio",
        "cod": "codice scuola", "contr": "tipo contratto", "ore": "ore spezzone", "catt": "tipo cattedra", "posto": "tipo posto"}
def key(h): return re.sub(r"\s+", "", (h or "").lower())
def colmap(hdr):
    k = [key(h) for h in hdr]; m = {}
    for name, lab in WANT.items():
        lab = key(lab)
        for i, h in enumerate(k):
            if h == lab: m[name] = i
    return m if {"classe", "cod", "contr"} <= m.keys() else None
num = lambda s: s if re.fullmatch(r"\d+(\.\d+)?", (s or "").replace(",", ".")) else ""
def norm(v):
    cod = (v["classe"] or "").strip()
    cod = cod if re.fullmatch(r"[A-Z][A-Z0-9]{3}", cod) else ""
    k = re.sub(r"\s+", "", v["contr"] or "").upper()
    contr = "SPEZZONE" if "SPEZZ" in k else "AL 30/06" if "TERMINE" in k or "DIDATT" in k else "AL 31/08" if "ANNUAL" in k or "31/08" in k else ""
    t = (v["catt"] or "").upper()
    catt = ("POSTO ORARIO DIVERSO COMUNE" if "ORARIO" in t and "DIVERSO" in t else "POSTO ORARIO STESSO COMUNE" if "ORARIO" in t
            else "ESTERNA DIVERSO COMUNE" if "ESTERNA" in t and "DIVERSO" in t else "ESTERNA STESSO COMUNE" if "ESTERNA" in t
            else "INTERNA" if "INTERNA" in t else "")
    p = (v["posto"] or "").upper()
    posto = next((x for kk, x in [("PSICOFIS","SOSTEGNO PSICOFISICO"),("VISTA","SOSTEGNO VISTA"),("UDITO","SOSTEGNO UDITO"),
                  ("SOSTEGNO","SOSTEGNO"),("INGLESE","LINGUA INGLESE"),("MOTORIA","EDUCAZIONE MOTORIA"),("METODO","METODO DIFFERENZIATO"),
                  ("NORMALE","NORMALE"),("COMUNE","COMUNE"),("OSPEDAL","OSPEDALIERA"),("CARCER","CARCERARIA")] if kk in p), "")
    g = (v["grad"] or "").strip().upper()
    return {"classe_cod": cod, "sostegno": "SI" if cod.startswith("AD") or posto.startswith("SOSTEGNO") else "NO",
            "tipo_grad": g if g in ("GPS","GAE","GUI") else "", "fascia": v["fascia"] if re.fullmatch(r"F\d", v["fascia"] or "") else "",
            "posizione": num(v["pos"]), "punteggio": num((v["punt"] or "").replace(",", ".")),
            "contratto": contr, "ore": num((v["ore"] or "").replace(",", ".")) if contr == "SPEZZONE" else "",
            "tipo_cattedra": catt, "tipo_posto": posto}
base, out = sys.argv[1], sys.argv[2]
with open(out, "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=FIELDS); w.writeheader()
    for n, d in enumerate(BOLL, 1):
        fn = os.path.join(base, f"Bollettino_TotaleNomine-{d}.pdf"); cm = None; c = 0
        with pdfplumber.open(fn) as pdf:
            for pg in pdf.pages:
                for t in pg.extract_tables():
                    for r in t:
                        m = colmap(r)
                        if m: cm = m; continue
                        if not cm or len(r) <= max(cm.values()): continue
                        v = {k: (r[i] or "").replace("\n", " ").strip() for k, i in cm.items()}
                        if not CODE.fullmatch(v["cod"]): continue
                        w.writerow({"anno_scolastico": "2026/27", "n_bollettino": n, "data_bollettino": f"{d[:4]}-{d[4:6]}-{d[6:]}",
                                    "cod_scuola": v["cod"], **norm(v)}); c += 1
        print(n, d, c, file=sys.stderr)
