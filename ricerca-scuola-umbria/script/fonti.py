"""fonti.py out.csv PROV:dir:media.tsv[:sito] ... -> provincia,data_pubblicazione,url_allegato,file_usato
Abbina ogni file usato al file pubblicato dello stesso giorno con il nome più simile."""
import sys, os, re, csv, difflib, urllib.parse
norm = lambda s: re.sub(r'[^a-z0-9]', '', urllib.parse.unquote(s).lower())
out = []
for arg in sys.argv[2:]:
    prov, d, med = arg.split(':', 2)
    M = [l.rstrip('\n').split('\t') for l in open(med) if l.strip()]
    M = [(m[0][:10], m[-1]) for m in M if m[-1].startswith('http')]
    for f in sorted(os.listdir(d)):
        data, nome = f[:10], re.sub(r'\.(pdf|xlsx)$', '', f[11:])
        nome = re.sub(r'^(terni-)', '', nome)
        c = [u for dd, u in M if dd == data and re.search(r'\.(pdf|xlsx)$', u, re.I) and not re.search(r'disponib|decreto|dispositivo|avviso', u, re.I)]
        c = [u for u in c if re.search(r'bollett|nomin|continuit|conferm', u, re.I)] or c
        m = re.search(r'turno-([0-9]+|[IVX]+)$', nome)
        if m:
            t = m.group(1); t2 = t.zfill(2) if t.isdigit() else t
            c = [u for u in c if re.search(r'(^|[^A-Za-z0-9])(' + t2 + r')([^A-Za-z0-9]|$)', u.rsplit('/', 1)[1])] or c
        best = max(c, key=lambda u: difflib.SequenceMatcher(None, norm(nome), norm(os.path.splitext(u.rsplit('/', 1)[1])[0])).ratio(), default='')
        out.append([prov, data, best, f])
w = csv.writer(open(sys.argv[1], 'w', newline='')); w.writerow(['provincia', 'data_pubblicazione', 'url_allegato', 'file_usato']); w.writerows(out)
print(len(out), 'senza url:', sum(1 for o in out if not o[2]))
