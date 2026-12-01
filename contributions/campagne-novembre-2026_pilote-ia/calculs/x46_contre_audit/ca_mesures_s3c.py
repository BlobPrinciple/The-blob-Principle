#!/usr/bin/env python3
"""X-46 contre-audit : (L = 4, mu = 2), 2 000 000 de pas, 48 graines par programme.
Usage : python3 -I ca_mesures_s3c.py > ca_mesures_s3c.out   (lit ca_tours_s3b.out, ca_tours_s3c.out et ../x46_table.out, chemins relatifs)"""
import json, math
def moy(v): return sum(v)/len(v)
def ect(v):
    m=moy(v); return math.sqrt(sum((x-m)**2 for x in v)/(len(v)-1))
c=[]; p=[]
for f in ("ca_tours_s3b.out","ca_tours_s3c.out"):
    for l in open(f,encoding="utf-8"):
        q=l.split()
        if q and q[0]=="cyc2" and q[2]=="4" and q[3]=="2.00": c.append(float(q[5]))
        if l.startswith("x46 "): d=json.loads(l[4:]); p.append(d["n_c"])
for l in open("../x46_table.out",encoding="utf-8"):
    if l.startswith("{"):
        d=json.loads(l)
        if d["L"]==4 and d["mu"]==2: p.append(d["n_c"])
se=math.sqrt(ect(c)**2/len(c)+ect(p)**2/len(p)); dif=moy(c)-moy(p)
print("(L = 4, mu = 2), 2 000 000 de pas, premier cinquième écarté")
print(f" cyc2 (graines 101 à 148) : n {len(c)}, moyenne {moy(c):.5f}, s {ect(c):.5f}")
print(f" pilote (4601 à 4624 et 9101 à 9124) : n {len(p)}, moyenne {moy(p):.5f}, s {ect(p):.5f}")
print(f" cyc2 − pilote : {dif:+.5f} ± {se:.5f} (t {dif/se:+.2f}) ; écart détectable (80 %, 5 %) : {2.8*se:.4f}")
print(f" règle fixée avant le bloc s3c : sous 2 sigma -> hasard ; verdict : {'hasard (pas de différence décelée)' if abs(dif/se)<2 else 'écart à examiner'}")
