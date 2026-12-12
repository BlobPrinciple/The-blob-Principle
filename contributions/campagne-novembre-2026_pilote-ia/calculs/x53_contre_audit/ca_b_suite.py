#!/usr/bin/env python3
"""X-53, contre-audit, seconde passe : ajouts (g) épaisseur et (h) cliques de x53_regge_trame.py, refaits avec ca_b.py.
Usage : python3 -I ca_b_suite.py > ca_b_suite.out"""
import sys, importlib.util, pathlib
from collections import defaultdict
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "18"]; sp.loader.exec_module(b)
data = b.build(18)
print("(g) épaisseur minimale : volume / (plus grande longueur)³, sur toute la trame")
print("battement   plate     sphère   hyperbolique")
for t in sorted(data):
    C, d = data[t]
    P, V, E, edges, interior, fmax, euler, deg, n = b.topo(C)
    row = []
    for geo in ("plate", "sphère", "hyperbolique"):
        L = b.dist(P[edges // n], P[edges % n], geo)[E]
        _, vol = b.dihedral_cm(L)
        row.append((vol / L.max(1) ** 3).min())
    print(f"{t:9d}  " + "  ".join(f"{x:.5f}" for x in row))
print("(h) cliques du graphe des fils")
for t in range(9, 16):
    C, d = data[t]
    P, V, E, edges, interior, fmax, euler, deg, n = b.topo(C)
    adj = defaultdict(set)
    for e in edges:
        u, v = divmod(int(e), n); adj[u].add(v); adj[v].add(u)
    tri = k4 = k5 = 0; quads = set()
    for u in range(n):
        for v in adj[u]:
            if v <= u: continue
            cv = {w for w in adj[u] & adj[v] if w > v}
            tri += len(cv)
            for w in cv:
                cw = {x for x in cv & adj[w] if x > w}
                for x in cw:
                    k4 += 1; quads.add((u, v, w, x))
                    k5 += len({y for y in cw & adj[x] if y > x})
    cells = {tuple(sorted(map(int, c))) for c in V}
    faces = {tuple(sorted(f)) for c in V for f in ((c[0], c[1], c[2]), (c[0], c[1], c[3]), (c[0], c[2], c[3]), (c[1], c[2], c[3]))}
    print(f"   battement {t} : {k4} groupes de quatre, {len(cells)} cellules, identiques : {quads == cells} ; {tri} triangles, {len(faces)} faces ; groupes de cinq : {k5}")
