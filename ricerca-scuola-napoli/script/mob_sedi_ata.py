"""Sedi disponibili ATA dopo la mobilità (prospetto organico): una riga per scuola e profilo."""
import pdfplumber, re, csv, sys
CODE = re.compile(r"NA[A-Z0-9]{8}")
src, out = sys.argv[1:3]
rows = []; xs = None
with pdfplumber.open(src) as pdf:
    for p in pdf.pages:
        ws = p.extract_words()
        h = {w["text"]: w["x0"] for w in ws if w["text"] in ("Denominazione", "Profilo", "Comune", "Disponibi")}
        if len(h) == 4: xs = h
        anc = sorted([w for w in ws if CODE.fullmatch(w["text"]) and w["x0"] < xs["Denominazione"]], key=lambda w: w["top"])
        tops = [a["top"] - 2 for a in anc] + [1e9]
        cells = [{"den": [], "pro": [], "com": [], "n": []} for _ in anc]
        for w in ws:
            if not anc or w["top"] < tops[0]: continue
            i = max(k for k in range(len(anc)) if w["top"] >= tops[k])
            if w["top"] > anc[i]["top"] + 30: continue
            x = w["x0"]
            k = "n" if x >= xs["Disponibi"] - 5 else "com" if x >= xs["Comune"] - 5 else "pro" if x >= xs["Profilo"] - 5 else "den" if x >= xs["Denominazione"] - 5 else None
            if k: cells[i][k].append((round(w["top"]), w["x0"], w["text"]))
        for a, c in zip(anc, cells):
            j = {k: " ".join(t for *_, t in sorted(v)) for k, v in c.items()}
            rows.append({"cod_scuola": a["text"], "scuola": j["den"], "profilo": j["pro"], "comune": j["com"], "posti_disponibili": j["n"]})
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows))
