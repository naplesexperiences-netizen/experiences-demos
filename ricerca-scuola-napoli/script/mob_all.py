import csv, os, re, sys, collections as C
sys.path.insert(0, os.path.dirname(__file__))
import mob_parse as M
src, out = sys.argv[1], sys.argv[2]
rows = [l.split(" ", 1) for l in open(sys.argv[3]).read().split("\n") if l]
FIELDS = ["anno_scolastico","personale","ordine_file","tipo_bollettino","data_bollettino","file_origine"] + M.FINAL
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader()
    for d, u in rows:
        name = os.path.basename(u)
        if "REGISTRO" in name or "SEDI-DISPONIBILI" in name: continue
        y = int(d[:4]); a = f"{y}/{str(y+1)[2:]}"
        low = name.lower()
        ordine = ("infanzia" if "infanzia" in low else "primaria" if "primaria" in low else
                  "secondaria I grado" if re.search(r"sec_i_g|i_grado|sc_sec_i_", low) else
                  "secondaria II grado" if re.search(r"ii_gr|sec_ii", low) else "ATA" if "ata" in low else "")
        tipo = "uscita interprovinciale" if "uscita" in low or "interprovinciali-in-uscita" in low else "movimenti in provincia"
        pers = "ATA" if "-ata-" in low or "personale-ata" in low else "docenti"
        meta = {"anno_scolastico": a, "personale": pers, "ordine_file": ordine, "tipo_bollettino": tipo, "data_bollettino": d, "file_origine": name}
        st = C.Counter(); xt = 5 if pers == "ATA" else 3
        import io
        best = None
        modes = (False, True) if M.pdfplumber.open(os.path.join(src, name)).pages.__len__() <= 20 else (False,)
        for cen in modes:
            buf = io.StringIO(); bw = csv.DictWriter(buf, fieldnames=FIELDS)
            n = M.parse(os.path.join(src, name), y, bw, meta, st, xtol=xt, centered=cen, anchor="classe" if pers == "ATA" else "dob")
            buf.seek(0); rr = list(csv.DictReader(buf, fieldnames=FIELDS))
            score = sum(bool(r["dest_cod_scuola"]) + bool(r["tit_cod_scuola"]) + bool(r["classe_dest_cod"]) for r in rr)
            if best is None or score > best[0]: best = (score, rr, cen)
        for r in best[1]: w.writerow(r)
        n = len(best[1]); print("centrato" if best[2] else "alto", end=" ")
        print(n, name, flush=True)
