#!/usr/bin/env python3
"""X-47, contre-audit, second passage : chaque citation « … » du carnet est-elle une sous-chaîne exacte d'un fichier du dépôt ?
Comparaison à espaces et sauts de ligne normalisés (un espace), apostrophes et guillemets tels quels. Usage : python3 ca2_citations.py carnet racine_du_depot"""
import os, re, sys
carnet, racine = sys.argv[1], sys.argv[2]
def norm(s): return re.sub(r"\s+", " ", s.replace(" ", " ").replace(" ", " "))
texte = open(carnet, encoding="utf-8").read()
cits = re.findall(r"«\s*(.+?)\s*»", texte, flags=re.S)
corpus = {}
for d, _, fs in os.walk(racine):
    if "/.git" in d: continue
    for f in fs:
        p = os.path.join(d, f)
        if os.path.abspath(p) == os.path.abspath(carnet) or not f.endswith((".md", ".txt", ".out", ".py", ".c")): continue
        try: corpus[os.path.relpath(p, racine)] = norm(open(p, encoding="utf-8").read())
        except Exception: pass
for c in cits:
    n = norm(c); o = [k for k, v in corpus.items() if n in v]
    fil = [k for k in o if "FIL_5" in k]
    print(f"{'TROUVÉE ' if o else 'ABSENTE '} « {n[:90]}{'…' if len(n) > 90 else ''} » : {len(o)} fichier(s){' dont FIL_5' if fil else ''}{'' if not o or fil else ' : ' + ', '.join(sorted(o)[:2])}")
