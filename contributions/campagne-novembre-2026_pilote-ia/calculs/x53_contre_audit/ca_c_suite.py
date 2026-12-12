#!/usr/bin/env python3
"""X-53, contre-audit, partie C, suite. (1) Le graphe seul distingue-t-il les fils de grille de soutien 4 des diagonales
de face de soutien 4 ? Invariants locaux : degrés des deux bouts, nombre de fils entre les voisins communs.
(2) Le long de chaque famille du master, le plus petit « plus grand déficit ».
Usage : python3 -I ca_c_suite.py > ca_c_suite.out"""
import sys, math, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
here = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("b", here / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "15"]; sp.loader.exec_module(b)
DEG = 180 / math.pi
print("python3 -I ca_c_suite.py")
data = b.build(15)
CL = {0: "G8", 5: "G8", 3: "G4", 1: "D4", 4: "D4", 2: "D6"}
for t in (12, 15):
    C, d = data[t]
    P, V, E, edges, interior, *_ = b.topo(C)
    n = len(P)
    nb = [set() for _ in range(n)]
    for e in edges:
        i, j = int(e // n), int(e % n); nb[i].add(j); nb[j].add(i)
    deg = np.array([len(s) for s in nb])
    cls = {}
    for k in range(6):
        for e in E[:, k]:
            cls[int(e)] = CL[k]
    sig = {}
    for e in np.nonzero(interior)[0]:
        i, j = int(edges[e] // n), int(edges[e] % n)
        com = nb[i] & nb[j]
        inner = sum(1 for x in com for y in com if x < y and y in nb[x])
        key = (len(com), tuple(sorted((int(deg[i]), int(deg[j])))), inner)
        sig.setdefault(cls[int(e)], set()).add(key)
    g4 = {k[1] for k in sig["G4"]}; d4 = {k[1] for k in sig["D4"]}
    print(f"battement {t} : couples de degrés des bouts, fils de grille de soutien 4 : {sorted(g4)}")
    print(f"            diagonales de face de soutien 4 : {sorted(d4)}")
    print(f"            couples communs aux deux classes : {sorted(g4 & d4)}")
    s4g = {k for k in sig['G4']}; s4d = {k for k in sig['D4']}
    print(f"            signatures (voisins communs, degrés, fils entre voisins communs) communes : {sorted(s4g & s4d)}")
# (2) familles
sp2 = importlib.util.spec_from_file_location("c", here / "ca_c.py")
src = (here / "ca_c.py").read_text().replace("\nmain()\n", "\n")
ns = {"__file__": str(here / "ca_c.py"), "__name__": "c"}
sys.argv = ["x"]
exec(compile(src, "ca_c.py", "exec"), ns)
fam = {"1/(1+κt)": lambda k, t: 1 / (1 + k * t), "exp(−κt)": lambda k, t: math.exp(-k * t),
       "(1+t)^(−κ)": lambda k, t: (1 + t) ** (-k)}
for nom, f in fam.items():
    ks = np.arange(0, 3.0, 0.0002)
    U = np.array([f(k, 8) / f(k, 4) for k in ks]); W = np.array([f(k, 6) / f(k, 4) for k in ks])
    p, vol = ns["vect"](U, W)
    i = int(np.argmin(p))
    print(f"{nom} : le long de la famille, plus petit « plus grand déficit » {p[i] * DEG:.2f}° à κ = {ks[i]:.4f}")
