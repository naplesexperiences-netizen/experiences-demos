"""Nomine dai bollettini supplenze in formato SIDI ("Bollettino totale nomine"), per qualunque provincia.
Uso: python3 -I estrai_bollettini_sidi.py <SIGLA[+SIGLA]> <out.csv> <pdf...>   (la provincia di ogni riga è la sigla del codice scuola)
I file sono ordinati per nome (che inizia con la data di pubblicazione): il numero del turno è l'ordine.
Il numero del turno si legge dal nome del file quando c'è (II-turno, ottavo, bollettino-5); con ORDINE=1 si usa solo l'ordine.
I file pubblicati lo stesso giorno (es. un file per ordine di scuola) contano come un solo turno.
Un file con "continuit" nel nome è l'elenco delle conferme sul sostegno per continuità, senza numero di turno.
Un file senza intestazione SIDI (es. disponibilità) viene saltato.
Le colonne sono prese per nome d'intestazione e si leggono solo quelle a vocabolario controllato:
cognome, nome e data di nascita non vengono mai letti."""
import pdfplumber, csv, re, sys, os
sigla, out, files = sys.argv[1], sys.argv[2], sorted(sys.argv[3:], key=os.path.basename)
CODE = re.compile("(?:" + sigla.replace("+", "|") + r")[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}")  # SIGLA può essere BA+BT (un Ambito, due province)
FIELDS = ["provincia", "anno_scolastico", "procedura", "n_turno", "data_pubblicazione", "file", "classe_cod", "classe_desc", "sostegno", "tipo_grad", "fascia",
          "posizione", "punteggio", "cod_scuola", "contratto", "ore", "tipo_cattedra", "tipo_posto"]
WANT = {"classe": ("classe di concorso", "classe concorso"), "grad": "tipo graduatoria", "fascia": "fascia", "pos": "posizione", "punt": "punteggio",
        "cod": "codice scuola", "contr": "tipo contratto", "ore": "ore spezzone", "catt": "tipo cattedra", "posto": "tipo posto"}
def key(h): return re.sub(r"\s+", "", (h or "").lower())
def colmap(hdr):
    k = [key(h) for h in hdr]; m = {}
    for name, lab in WANT.items():
        for i, h in enumerate(k):
            labs = [key(x) for x in (lab if isinstance(lab, tuple) else (lab,))]
            if (h in labs or h[::-1] in labs) and name not in m: m[name] = i  # intestazioni ruotate: pdfplumber le legge al contrario
    return m if {"classe", "cod", "contr"} <= m.keys() else None
num = lambda s: s if re.fullmatch(r"\d+(\.\d+)?", (s or "").replace(",", ".")) else ""
def norm(v):
    cod = (v.get("classe") or "").strip()[:4]
    cod = cod if re.fullmatch(r"[A-Z][A-Z0-9]{3}", cod) else ""
    k = re.sub(r"\s+", "", v.get("contr") or "").upper()
    contr = "SPEZZONE" if "SPEZZ" in k else "AL 30/06" if "TERMINE" in k or "DIDATT" in k or "30/06" in k else "AL 31/08" if "ANNUAL" in k or "31/08" in k else ""
    t = re.sub(r"\s+", " ", v.get("catt") or "").upper()
    catt = ("POSTO ORARIO DIVERSO COMUNE" if "ORARIO" in t and "DIVERSO" in t else "POSTO ORARIO STESSO COMUNE" if "ORARIO" in t
            else "ESTERNA DIVERSO COMUNE" if "ESTERNA" in t and "DIVERSO" in t else "ESTERNA STESSO COMUNE" if "ESTERNA" in t
            else "INTERNA" if "INTERNA" in t else "")
    p = re.sub(r"\s+", "", v.get("posto") or "").upper()
    posto = next((x for kk, x in [("PSICOFIS", "SOSTEGNO PSICOFISICO"), ("VISTA", "SOSTEGNO VISTA"), ("UDITO", "SOSTEGNO UDITO"),
                  ("SOSTEGNO", "SOSTEGNO"), ("INGLESE", "LINGUA INGLESE"), ("MOTORIA", "EDUCAZIONE MOTORIA"), ("METODO", "METODO DIFFERENZIATO"),
                  ("NORMALE", "NORMALE"), ("COMUNE", "COMUNE"), ("OSPEDAL", "OSPEDALIERA"), ("CARCER", "CARCERARIA")] if kk in p), "")
    g = (v.get("grad") or "").strip().upper()
    desc = re.sub(r"\s+", " ", (v.get("classe") or "").split(" - ", 1)[1]).strip().upper() if cod and " - " in (v.get("classe") or "") else ""
    return {"classe_cod": cod, "classe_desc": desc if re.fullmatch(r"[A-Z0-9 ,.'()/\-ÀÈÉÌÒÙ]{3,200}", desc) else "", "sostegno": "SI" if cod.startswith("AD") or posto.startswith("SOSTEGNO") else "NO",
            "tipo_grad": g if g in ("GPS", "GAE", "GUI") else "", "fascia": v.get("fascia") if re.fullmatch(r"F\d", v.get("fascia") or "") else "",
            "posizione": num(v.get("pos")), "punteggio": num((v.get("punt") or "").replace(",", ".")),
            "contratto": contr, "ore": num((v.get("ore") or "").replace(",", ".")) if contr == "SPEZZONE" else "",
            "tipo_cattedra": catt, "tipo_posto": posto}
def righe(fn):
    """Righe di tabella da PDF (pdfplumber) o da Excel (openpyxl, solo valori)."""
    if fn.lower().endswith((".xlsx", ".xlsm")):
        import openpyxl
        wb = openpyxl.load_workbook(fn, read_only=True, data_only=True)
        for ws in wb.worksheets:
            for r in ws.iter_rows(values_only=True):
                yield ["" if c is None else str(c) for c in r]
        return
    with pdfplumber.open(fn) as pdf:
        for pg in pdf.pages:
            for t in pg.extract_tables():
                yield from t

ROM = {r: i for i, r in enumerate("i ii iii iv v vi vii viii ix x xi xii xiii xiv xv".split(), 1)}
ORD = {w: i for i, w in enumerate("primo secondo terzo quarto quinto sesto settimo ottavo nono decimo undicesimo dodicesimo tredicesimo".split(), 1)}
def turno_dal_nome(b):
    """Numero del turno scritto nel nome del file (romano, ordinale o 'bollettino-N'); None se non c'è."""
    b = b.lower()[11:]  # salta la data
    R = "|".join(sorted(ROM, key=len, reverse=True))
    for pat in (r"(?:^|[-_])(" + R + r")[-_]turno", r"turno[-_](" + R + r")(?:[-_.]|$)"):
        m = re.search(pat, b)
        if m: return ROM[m.group(1)]
    m = re.search(r"(?:^|[-_])(" + "|".join(ORD) + r")[-_]", b)
    if m: return ORD[m.group(1)]
    m = re.search(r"(?:^|[-_])(" + R + r")[-_]di[-_]nomin", b)
    if m: return ROM[m.group(1)]
    for pat in (r"[-_]n[-_](\d{1,2})(?:[-_.]|$)", r"turno[-_](\d{1,2})(?:[-_.]|$)", r"(?:bollettino|sedi-assegnate|nomine)[-_](?:n[-_])?(\d{1,2})(?:[-_.]|$)", r"(?:^|[-_])(\d{1,2})[-_]bollettino"):
        m = re.search(pat, b)
        if m: return int(m.group(1))
    return None

n = 0; gprec = None
with open(out, "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=FIELDS); w.writeheader()
    for fn in files:
        cm = None; c = 0; rows = []
        try:
            for r in righe(fn):
                if True:
                    if True:
                        if True:
                            m = colmap(r)
                            if m: cm = m; continue
                            if not cm or len(r) <= max(cm.values()): continue
                            v = {k: (r[i] or "").replace("\n", " ").strip() for k, i in cm.items()}
                            v["cod"] = v["cod"].replace(" ", "")
                            if not CODE.fullmatch(v["cod"]): continue
                            rows.append(v)
        except Exception as e:
            print("ERR", os.path.basename(fn), e, file=sys.stderr); continue
        if not rows: print("  saltato (nessuna tabella SIDI):", os.path.basename(fn), file=sys.stderr); continue
        b = os.path.basename(fn); cont = "continuit" in b.lower()
        if not cont:
            g = b[:10]  # stessa data di pubblicazione = stesso turno (es. zip con un file per ordine di scuola)
            t = None if os.environ.get("ORDINE") else turno_dal_nome(b)
            if t: n = t
            elif g != gprec: n += 1
            gprec = g
        for v in rows:
            w.writerow({"provincia": v["cod"][:2], "anno_scolastico": "2026/27", "procedura": "conferma continuità sostegno" if cont else "nomina da GPS/GAE",
                        "n_turno": "" if cont else n, "data_pubblicazione": b[:10], "file": b,
                        "cod_scuola": v["cod"], **norm(v)})
        print("C" if cont else n, b[:70], len(rows), file=sys.stderr)
