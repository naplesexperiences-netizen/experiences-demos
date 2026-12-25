"""Estrae le nomine dai bollettini dell'Ambito Territoriale di Salerno (adattato dallo script di Napoli) (PDF esportati da Excel).
Riconosce le colonne dall'intestazione di ogni pagina; scarta cognome, nome e data di nascita."""
import pdfplumber, csv, sys, re, os
CODE = re.compile(os.environ.get("SIGLA", "SA") + r"[A-Z]{2}(?=[A-Z0-9]{0,5}\d)[A-Z0-9]{6}(?![A-Z0-9])")
OUT = ["classe","tipo_grad","fascia","elenco_agg","posizione","punteggio","ordine_nomina","l104","riserva",
       "cod_scuola","scuola","contratto","ore","tipo_cattedra","tipo_posto","operazione"]
def canon(lbl):
    l = lbl.lower()
    if "cognome" in l or re.search(r"\bnome\b", l) and "nomina" not in l or "nascita" in l or "inclusione" in l: return None
    if "codice" in l and "scuola" in l: return "cod_scuola"
    if "denominazione" in l: return "scuola"
    if "classe" in l and "origine" not in l and "codice" not in l: return "classe"
    if "graduat" in l: return "tipo_grad"
    if "fascia" in l: return "fascia"
    if "elenco" in l: return "elenco_agg"
    if "posizione" in l: return "posizione"
    if "punteggio" in l: return "punteggio"
    if "ordine" in l: return "ordine_nomina"
    if "104" in l or "precedenza" in l: return "l104"
    if "riserva" in l: return "riserva"
    if "contratto" in l: return "contratto"
    if "ore" in l.split() or "spezzone" in l: return "ore"
    if "cattedra" in l: return "tipo_cattedra"
    if "posto" in l: return "tipo_posto"
    if "operazione" in l or "zione" in l: return "operazione"
    return None
def header(words):
    keys = [w for w in words if w["text"].lower() in ("punteggio","fascia","posizione")]
    if not keys: return None
    top = min(w["top"] for w in keys)
    hw = [w for w in words if top-18 <= w["top"] <= top+22 and not CODE.fullmatch(w["text"])]
    hw.sort(key=lambda w: w["x0"]); groups=[]
    for w in hw:
        if groups and w["x0"] <= groups[-1]["x1"] + 3.5:
            g=groups[-1]; g["x1"]=max(g["x1"],w["x1"]); g["w"].append(w)
        else: groups.append({"x0":w["x0"],"x1":w["x1"],"w":[w]})
    cols=[]
    for g in groups:
        lbl=" ".join(x["text"] for x in sorted(g["w"],key=lambda x:(round(x["top"]),x["x0"])))
        cols.append((g["x0"], g["x1"], canon(lbl), lbl))
    return max(w["bottom"] for w in hw), cols
def colfor(x0, x1, cols):
    c=(x0+x1)/2; best=None; bd=1e9
    for a,b,k,_ in cols:
        d = 0 if a-2<=c<=b+2 else min(abs(c-a),abs(c-b))
        if d<bd: bd,best=d,k
    return best
def parse(src, writer, meta, anchor=None):
    anchor = anchor or CODE
    n=0; cols=None
    with pdfplumber.open(src) as pdf:
        for p in pdf.pages:
            words = p.extract_words()
            h = header(words)
            hb = -1
            if h: hb, cols = h
            if cols is None: cols = []
            anchors = sorted([w for w in words if anchor.fullmatch(w["text"]) and w["top"]>hb], key=lambda w:w["top"])
            if not anchors: continue
            mids=[(anchors[i]["top"]+anchors[i+1]["top"])/2 for i in range(len(anchors)-1)]
            rows=[{} for _ in anchors]
            for w in words:
                if w["top"]<=hb+1: continue
                i=sum(1 for m in mids if w["top"]>m)
                if abs(w["top"]-anchors[i]["top"])>45: continue
                rows[i].setdefault("_all",[]).append((round(w["top"]),w["x0"],w["x1"],w["text"]))
                k=colfor(w["x0"],w["x1"],cols) if cols else None
                if k: rows[i].setdefault(k,[]).append((round(w["top"]),w["x0"],w["text"]))
            for ai, r in enumerate(rows):
                v={k:" ".join(t for *_,t in sorted(r.get(k,[]))) for k in OUT}
                v["_all"]=r.get("_all",[])
                m=CODE.search(v["cod_scuola"]) or CODE.search(v["scuola"])
                if not m and anchor is CODE:
                    for k in OUT: v[k]=v[k].replace(anchors[ai]["text"],"").strip()
                    v["cod_scuola"]=anchors[ai]["text"]
                if m:
                    rest=(v["cod_scuola"]+" "+v["scuola"]).replace(m.group(0)," ")
                    v["cod_scuola"]=m.group(0)
                    if not v["scuola"] or m.group(0) in v["scuola"]: v["scuola"]=re.sub(r"\s+"," ",rest).strip()
                writer.writerow({**meta, **v}); n+=1
    return n
if __name__=="__main__":
    w=csv.DictWriter(sys.stdout, fieldnames=OUT, extrasaction="ignore"); w.writeheader()
    print(parse(sys.argv[1], w, {}), file=sys.stderr)
