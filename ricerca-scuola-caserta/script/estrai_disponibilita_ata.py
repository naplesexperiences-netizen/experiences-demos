"""Sedi disponibili ATA dell'AT di Caserta: una riga per posto (file senza dati personali).
Uso: python3 -I estrai_disponibilita_ata.py <cartella_pdf> <out.csv>"""
import pdfplumber, csv, re, sys, os
CODE = re.compile(r"CE[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}")
FILES = [  # file, procedura, profilo, fase
    ("AT-DISPONIBILITA-integrate-e-modificate-1.pdf", "supplenze t.d.", "AT", "2026-09-04 I turno (errata corrige)"),
    ("DISPONIBILITA-AA-CON-INTEGRAZIONE.pdf", "supplenze t.d.", "AA", "2026-09-10 II turno"),
    ("DISPONIBILITA-AT-CON-INTEGRAZIONE.pdf", "supplenze t.d.", "AT", "2026-09-10 II turno"),
    ("DISPONIBILITA-CS-CON-INTEGRAZIONE.pdf", "supplenze t.d.", "CS", "2026-09-10 II turno"),
    ("SEDI-DISPONIBILI-AA-modello.pdf", "supplenze t.d.", "AA", "2026-10-01 turno successivo"),
    ("SEDI-DISPONIBILITa-CS-modello-1.pdf", "supplenze t.d.", "CS", "2026-10-01 turno successivo"),
    ("SEDI-DISPONIBILI-OPERATORE-AZIENDA-AGRARIA-modello.pdf", "supplenze t.d.", "OPAZAG", "2026-10-01 turno successivo"),
    ("DISPONIBILITa-AA.pdf", "supplenze t.d.", "AA", "2026-10-21 III turno"),
    ("DISPONIBILITA-TERZO-TURNO-CS.pdf", "supplenze t.d.", "CS", "2026-10-21 III turno"),
    ("DISPONIBILITa-CS.pdf", "supplenze t.d.", "CS", "2026-11-10 IV turno"),
    ("DISPONIBILITA-INTEGRAZIONE-QUARTO-TURNO-AA.pdf", "supplenze t.d.", "AA", "2026-11-11 IV turno (integrazione)"),
    ("DISPONIBILITA-INTEGRAZIONE-QUARTO-TURNO-CS.pdf", "supplenze t.d.", "CS", "2026-11-11 IV turno (integrazione)"),
    ("DISPONIBILITA-QUINTO-TURNO-AA.pdf", "supplenze t.d.", "AA", "2026-11-26 V turno"),
    ("DISPONIBILITa-CS-QUINTO-TURNO-SUPPLENZA.pdf", "supplenze t.d.", "CS", "2026-11-26 V turno"),
    ("OD-AA.pdf", "immissioni in ruolo", "AA", "2026-08-12"), ("OD-AT.pdf", "immissioni in ruolo", "AT", "2026-08-12"),
    ("OD-CS.pdf", "immissioni in ruolo", "CS", "2026-08-12"),
    ("disponibilita-su-scuola-profili-dopo-i-movimenti.pdf", "disponibilità dopo la mobilità", None, "2026-07-06"),
]
OUT = ["procedura","fase","profilo","area_at","cod_scuola","comune_testo","scadenza","tempo","ore_part_time","posti","file"]
rows = []
base, out = sys.argv[1], sys.argv[2]
for fn, proc, prof, fase in FILES:
    n0 = len(rows)
    with pdfplumber.open(os.path.join(base, fn)) as pdf:
        for p in pdf.pages:
            ws = p.extract_words()
            anc = sorted([w for w in ws if CODE.fullmatch(w["text"])], key=lambda w: w["top"])
            mids = [(anc[i]["top"] + anc[i + 1]["top"]) / 2 for i in range(len(anc) - 1)]
            band = [[] for _ in anc]
            for w in ws:
                if not anc or w["top"] < anc[0]["top"] - 25: continue
                i = sum(1 for m in mids if w["top"] > m)
                if abs(w["top"] - anc[i]["top"]) < 25: band[i].append(w)
            for a, b in zip(anc, band):
                txt = " ".join(w["text"] for w in sorted(b, key=lambda w: (round(w["top"]), w["x0"])))
                after = " ".join(w["text"] for w in sorted(b, key=lambda w: w["x0"]) if w["x0"] > a["x1"])
                r = {c: "" for c in OUT}
                r.update(procedura=proc, fase=fase, cod_scuola=a["text"], file=fn)
                pr = prof
                if pr is None:
                    m = re.search(r"\b(DSGA|AA|AT|CS|OA|CU|GU|IF)\b", after); pr = m.group(1) if m else ""
                r["profilo"] = {"OA": "OPAZAG", "CU": "CUO", "GU": "GUA", "IF": "INF"}.get(pr, pr)
                m = re.search(r"\bAR\d{2}\b", txt); r["area_at"] = m.group(0) if m else ""
                if re.search(r"\bOD\b|31-?ago|31/08", txt, re.I): r["scadenza"] = "31/08"
                elif re.search(r"\bOF\b|30-?giu|30/06", txt, re.I): r["scadenza"] = "30/06"
                m = re.search(r"\b(\d{1,2})\s*(?:/V|H\b|ORE)", txt, re.I)
                if re.search(r"\bTP\b|TEMPO PIENO", txt) and not m: r["tempo"] = "tempo pieno"
                elif m: r["tempo"] = "part time"; r["ore_part_time"] = m.group(1)
                if proc != "supplenze t.d.":
                    nums = re.findall(r"(?<![\w/])(\d{1,2})(?![\w/])", after)
                    r["posti"] = nums[-1] if nums else "1"
                else: r["posti"] = "1"
                rows.append(r)
    print(fn, len(rows) - n0, file=sys.stderr)
with open(out, "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=OUT); w.writeheader(); w.writerows(rows)
