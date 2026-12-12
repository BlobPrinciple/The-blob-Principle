#!/usr/bin/env python3
"""X-53, contre-audit : sur la trame, nombre de triangles du graphe des fils qui contiennent un fil
(= voisins communs de ses deux bouts) contre son soutien (nombre de cellules autour), battements 9 et 12.
Usage : python3 -I ca_triangles.py > ca_triangles.out"""
import sys, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "12"]; sp.loader.exec_module(b)
print("python3 -I ca_triangles.py")
data = b.build(12)
for t in (9, 12):
    C, d = data[t]
    P, V, E, edges, interior, *_ = b.topo(C)
    n = len(P)
    voisins = [set() for _ in range(n)]
    for e in edges:
        i, j = int(e // n), int(e % n); voisins[i].add(j); voisins[j].add(i)
    tri = np.array([len(voisins[int(e // n)] & voisins[int(e % n)]) for e in edges])
    sout = np.bincount(E.ravel(), minlength=len(edges))
    print(f"battement {t} : {interior.sum()} fils intérieurs ; triangles = soutien sur tous : {bool((tri[interior] == sout[interior]).all())} ; "
          f"fils de bord : triangles − soutien = 1 sur {int(((tri - sout)[~interior] == 1).sum())} des {int((~interior).sum())} ; "
          f"moyenne du soutien sur les fils intérieurs : {sout[interior].mean():.3f} ; minimum : {sout[interior].min()}")
