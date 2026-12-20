"""fonti_documenti.py <cartella di lavoro con una sottocartella per provincia> <out.csv> — elenco dei documenti trovati per provincia, con colonna usato (sì se il file è in nomine.csv)."""
import csv, glob, os, sys
S, out = sys.argv[1], sys.argv[2]
DIRS = {"pa": "PA", "ct": "CT", "me": "ME", "ag": "AG", "cl-en": "CL/EN", "rg": "RG", "sr": "SR", "tp": "TP"}
usati = set()
for f in glob.glob(f"{S}/*/nomine.csv"):
    for r in csv.DictReader(open(f)): usati.add(r["file"])
def usato(data, url):
    pref = f"{data}_{url.rstrip('/').split('/')[-2]}_"  # anche i file estratti da uno zip iniziano con data_id_
    return "si" if any(u.startswith(pref) for u in usati) else ""
PERSONALI = __import__("re").compile(r"(?i)revoca-provv|provvedimento-individuale|rinuncia-[a-z]+-[a-z]+")
righe = []
for d, sig in DIRS.items():
    p = f"{S}/{d}/da_scaricare.tsv"
    if not os.path.exists(p): continue
    for l in open(p):
        data, tipo, url = l.rstrip("\n").split("\t")[:3]
        if PERSONALI.search(os.path.basename(url)): continue  # provvedimenti su una singola persona: il nome è nel file
        righe.append([sig, data, tipo, os.path.basename(url), usato(data, url), url])
for b, idd in [("2026-08-28_argo_continuita.pdf", ""), ("2026-08-31_argo_rettifica-turno-I.pdf", ""), ("2026-09-14_argo_turno-II_bollettino.pdf", ""), ("2026-10-06_argo_turno-III_bollettino.pdf", ""), ("2026-10-13_argo_turno-IV_bollettino.pdf", "")]:
    righe.append(["PA", b[:10], "nomine", b[11:], "si" if b in usati else "", "https://portaleargo.it/albopretorio/online/#/EP21226 (albo pretorio AT Palermo)"])
righe.sort()
with open(out, "w", newline="") as fo:
    w = csv.writer(fo); w.writerow(["provincia", "data_post", "tipo", "documento", "usato", "url"]); w.writerows(righe)
print(len(righe), "documenti,", sum(r[4] == "si" for r in righe), "usati")
