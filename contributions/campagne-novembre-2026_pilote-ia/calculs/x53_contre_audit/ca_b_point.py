#!/usr/bin/env python3
"""Cube de la maille qui contient un point fixe, aux battements 9, 12, 15, 18 : l'écart à la cible diminue-t-il ?
Usage : python3 -I ca_b_point.py > ca_b_point.out"""
import sys, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "18"]; sp.loader.exec_module(b)
data = b.build(18)
points = [(0.45, 0.30, 0.12), (0.60, 0.20, 0.07), (0.93, 0.75, 0.40)]
for geo in ("sphère", "hyperbolique"):
    for p in points:
        out = []
        for t in (9, 12, 15, 18):
            C, d = data[t]
            P, V, E, edges, interior, *_ , n = b.topo(C)
            eps, part, vol = b.regge(P, V, E, edges, interior, geo)
            h = b.S // 2 ** (t // 3)
            cub = (C.sum(1) // 4) // h
            m = np.all(cub == (np.array(p) * b.S) // h, axis=1)
            out.append(f"{t}: {part[m].sum() / vol[m].sum() / b.TARGET[geo]:.4f} ({m.sum()} cellules)")
        r = np.linalg.norm(np.array(p) - b.BARY / b.S)
        print(f"{geo:12s} point {p} (à {r:.3f} du centre) : " + " ; ".join(out))
