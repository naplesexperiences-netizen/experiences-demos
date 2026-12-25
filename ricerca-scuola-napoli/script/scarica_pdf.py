"""Riscarica i PDF originali elencati in fonti_documenti.csv nella cartella indicata (default: pdf/, esclusa da git).
I PDF contengono nomi e cognomi: non vanno committati né ripubblicati."""
import csv, os, sys, urllib.parse, urllib.request
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "pdf")
os.makedirs(dest, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "..", "fonti_documenti.csv")) as f, open(os.path.join(dest, "download.tsv"), "w") as m:
    for r in csv.DictReader(f):
        if not r["nome_file_locale"]: continue
        out = os.path.join(dest, r["nome_file_locale"])
        if not os.path.exists(out):
            url = urllib.parse.quote(r["url"], safe=":/")
            urllib.request.urlretrieve(url, out); print("scaricato", r["nome_file_locale"])
        a = r["anno_scolastico"].replace("/", "-")
        m.write("\t".join([a, r["data"], r["tipo_documento"], r["n"], r["nome_file_locale"], r["url"]]) + "\n")
