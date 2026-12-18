import csv, re, sys, os, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
import parse2 as P
base, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
META = ["anno_scolastico","documento","n_documento","data_documento","file_origine"]
def norm(r):
    g = r["tipo_grad"] + " " + r["fascia"]
    m = re.search(r"\b(GPS|GAE|GUI|GI)\b", g); r["tipo_grad"] = m.group(1) if m else r["tipo_grad"]
    m = re.search(r"F(?:ascia)?\s*(\d)", r["fascia"], re.I); r["fascia"] = f"F{m.group(1)}" if m else r["fascia"]
    s = r["scuola"]
    for w in ("FINO", "AL TERMINE", "DELLE ATTIVITA' DIDATTICHE"):
        if s.startswith(w + " "): s = s[len(w)+1:]
    r["scuola"] = s.strip(" -")
    c = (r["contratto"] + " " + r["ore"]).upper()
    r["contratto_norm"] = ("SPEZZONE" if "SPEZZ" in c else "AL 30/06" if "TERMINE" in c or "DIDATT" in c
                           else "AL 31/08" if "ANNUAL" in c or "31/08" in c else r["contratto"])
    m = re.search(r"\b([A-Z]{1,2}[0-9A-Z]{2,3})\b\s*-", r["classe"]) or re.search(r"\b(A[A-Z]{3}|[A-Z]{4}|A\d{3}|B\d{3}|[A-Z]\d{3})\b", r["classe"])
    r["classe_cod"] = m.group(1) if m else ""
    r["sostegno"] = "SI" if r["classe_cod"].startswith("AD") or "SOSTEGNO" in r["tipo_posto"].upper() else "NO"
    for k in ("punteggio","ore"):
        r[k] = r[k].replace(",", ".")
        if not re.fullmatch(r"[\d.]*", r[k]): r[k] = re.sub(r"[^\d.]", "", r[k])
    return r
FIELDS = META + ["classe_cod"] + P.OUT + ["contratto_norm","sostegno"]
FIELDS.remove("operazione") if False else None
groups = {}
for line in open(sys.argv[3]):
    a,d,k,i,name,u = line.rstrip("\n").split("\t")
    if k == "ultimi_nominati": continue
    groups.setdefault(k, []).append((a,d,k,name))
import os.path
for k, items in groups.items():
    with open(f"{outdir}/{k}.csv","w",newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader()
        class N:
            def writerow(self, r): w.writerow(norm(r))
        for a,d,_,name in items:
            fn = f"{base}/{name}"
            if not os.path.exists(fn):
                alt=[x for x in os.listdir(base) if x.startswith(name[:8]+k) and d in x]
                fn = f"{base}/{alt[0]}" if alt else fn
            num = int(re.search(rf"{k}_(\d+)_", os.path.basename(fn)).group(1))
            n = P.parse(fn, N(), {"anno_scolastico":a.replace("-","/"),"documento":k,"n_documento":num,"data_documento":d,"file_origine":os.path.basename(fn)})
            print(k, os.path.basename(fn), n, flush=True)
