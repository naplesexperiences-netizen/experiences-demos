"""Estrae tutti i bollettini supplenze 2026/27 dell'AT Salerno in una tabella anonima.
Uso: python3 -I estrai_tutti.py <cartella_pdf> <out.csv>
Tiene solo campi a vocabolario controllato (codici, numeri, tipologie): cognome, nome,
data e provincia di nascita non vengono mai letti in uscita."""
import csv, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estrai_bollettino as P
BOLL = {1:"079",2:"051",3:"040",4:"081",5:"046",6:"047",7:"048",8:"049",9:"050",10:"041",11:"042",12:"043",13:"044",14:"045"}
DATE = {1:"2026-08-31",2:"2026-09-15",3:"",4:"",5:"",6:"2026-10-16",7:"",8:"",9:"2026-11-12",10:"2026-11-19",11:"2026-11-26",12:"",13:"",14:"2026-12-17"}
FIELDS = ["anno_scolastico","n_bollettino","classe_cod","sostegno","tipo_grad","fascia","posizione","punteggio",
          "cod_scuola","contratto","ore","tipo_cattedra","tipo_posto"]
sq = lambda s: re.sub(r"\s+", "", s or "").upper()
def norm(r, n):
    allw = sorted(r.get("_all", []))
    left = sq(" ".join(t for _, x0, x1, t in allw if x1 < 112))
    full = sq(" ".join(t for *_, t in allw))
    c = sq(r["classe"]); m = re.match(r"([A-Z0-9]{4})-", c) or re.search(r"([A-Z][A-Z0-9]{3})-", left)
    cod = m.group(1) if m else ""
    g = re.search(r"(GPS|GAE|GUI)", sq(r["tipo_grad"]) + c.replace("GUIDA", "")) or re.search(r"(GPS|GAE|GUI)", full.replace("GUIDA", ""))
    k = sq(r["contratto"]) + sq(r["ore"])
    if not re.search("SPEZZ|TERMINE|DIDATT|ANNUAL|31/08", k): k = full
    if not r["ore"]:
        mo = re.match(r"(\d+(?:[.,]\d)?)\s", r["tipo_cattedra"] + " ")
        if mo: r["ore"] = mo.group(1)
    contr = "SPEZZONE" if "SPEZZ" in k else "AL 30/06" if "TERMINE" in k or "DIDATT" in k else "AL 31/08" if "ANNUAL" in k or "31/08" in k else ""
    ore = re.sub(r"[^\d.]", "", r["ore"].replace(",", ".")) if contr == "SPEZZONE" else ""
    if contr == "SPEZZONE" and not ore:
        cand = [float(x.replace(",", ".")) for x in re.findall(r"(?<![\d.,])(\d{1,2}[.,][05])(?![\d])", " ".join(t for *_, t in allw))]
        cand = [x for x in cand if 1 <= x <= 25]
        ore = f"{cand[-1]:.1f}" if cand else ""
    t = sq(r["tipo_cattedra"]) or full
    catt = ("POSTO ORARIO DIVERSO COMUNE" if "ORARIO" in t and "DIVERSO" in t else "POSTO ORARIO STESSO COMUNE" if "ORARIO" in t
            else "ESTERNA DIVERSO COMUNE" if "ESTERNA" in t and "DIVERSO" in t else "ESTERNA STESSO COMUNE" if "ESTERNA" in t
            else "INTERNA" if "INTERNA" in t else "")
    p = sq(r["tipo_posto"]) or ""
    posto = next((v for key, v in [("PSICOFIS","SOSTEGNO PSICOFISICO"),("VISTA","SOSTEGNO VISTA"),("UDITO","SOSTEGNO UDITO"),
                  ("SOSTEGNO","SOSTEGNO"),("INGLESE","LINGUA INGLESE"),("MOTORIA","EDUCAZIONE MOTORIA"),("METODO","METODO DIFFERENZIATO"),
                  ("NORMALE","NORMALE"),("COMUNE","COMUNE"),("OSPEDAL","OSPEDALIERA"),("CARCER","CARCERARIA"),("ADULTI","ADULTI")] if key in p), "")
    num = lambda s: s if re.fullmatch(r"\d+(\.\d+)?", s.replace(",", ".")) else ""
    return {"anno_scolastico":"2026/27","n_bollettino":n,"classe_cod":cod,"sostegno":"SI" if cod.startswith("AD") or posto.startswith("SOSTEGNO") else "NO",
            "tipo_grad":g.group(1) if g else "","fascia":r["fascia"] if re.fullmatch(r"F\d", r["fascia"]) else (lambda m: m.group(1) if m else "")(re.search(r"(?:GPS|GAE|GUI)(F[123])", full)),
            "posizione":num(r["posizione"]),"punteggio":num(r["punteggio"].replace(",", ".")),
            "cod_scuola":r["cod_scuola"] if P.CODE.fullmatch(r["cod_scuola"]) else "","contratto":contr,"ore":ore,
            "tipo_cattedra":catt,"tipo_posto":posto}
base, out = sys.argv[1], sys.argv[2]
files = {f[:3]: f for f in os.listdir(base)}
with open(out, "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=FIELDS); w.writeheader()
    for n, pre in BOLL.items():
        class W:
            def writerow(self, r): w.writerow(norm(r, n))
        print(n, files[pre], P.parse(os.path.join(base, files[pre]), W(), {}), file=sys.stderr, flush=True)
