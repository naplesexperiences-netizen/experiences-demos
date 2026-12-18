import csv, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import parse2 as P
base, out, manifest = sys.argv[1:4]
A = re.compile(r"GPS|GUI|GAE|GI")
F = ["anno_scolastico","n_bollettino","data_report","classe_cod","classe","tipo_grad","fascia","posizione","punteggio","file_origine"]
with open(out,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=F); w.writeheader()
    class N:
        def __init__(s): s.m={}
        def writerow(s,r):
            t=" ".join(v for v in r.values() if v)
            m=re.search(r"^(.*?)\b(GPS|GUI|GAE|GI)\s+(F\d)\s+(\d+)\s+([\d.,]+)\s*(.*)$", t)
            if not m: print("SKIP",t); return
            cl=re.sub(r"\s+"," ",(m.group(1)+" "+m.group(6)).strip())
            c=re.match(r"([A-Z0-9]{4})\b", cl)
            w.writerow({**s.m,"classe_cod":c.group(1) if c else "","classe":cl,"tipo_grad":m.group(2),
                        "fascia":m.group(3),"posizione":m.group(4),"punteggio":m.group(5).replace(",",".")})
    for line in open(manifest):
        a,d,k,i,name,u=line.rstrip("\n").split("\t")
        if k!="ultimi_nominati": continue
        n=N(); n.m={"anno_scolastico":a.replace("-","/"),"n_bollettino":int(i),"data_report":d,"file_origine":name}
        print(name, P.parse(f"{base}/{name}", n, {}, anchor=A))
