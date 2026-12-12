#!/usr/bin/env python3
"""Tous les cubes de côté 1/8 (la taille de ceux de U) entièrement intérieurs (règle de sélection du pilote : c2 ≥ 1, c1 − c2 ≥ 2, c0 − c1 ≥ 2, c0 ≤ 6), aux battements 9 à 18 : rapport à la cible.
Usage : python3 -I ca_b_huitiemes.py > ca_b_huitiemes.out"""
import sys, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "18"]; sp.loader.exec_module(b)
data = b.build(18)
m = 8; cote = b.S // m
for t in sorted(data):
    C, d = data[t]
    P, V, E, edges, interior, *_, n = b.topo(C)
    c = (C.sum(1) // 4) // cote
    bon = (c[:, 2] >= 1) & (c[:, 1] - c[:, 2] >= 2) & (c[:, 0] - c[:, 1] >= 2) & (c[:, 0] <= m - 2)
    code = c[:, 0] + m * (c[:, 1] + m * c[:, 2])
    u, inv, cnt = np.unique(code[bon], return_inverse=True, return_counts=True)
    row = []
    for geo in ("sphère", "hyperbolique"):
        eps, part, vol = b.regge(P, V, E, edges, interior, geo)
        r = np.bincount(inv, weights=part[bon]) / np.bincount(inv, weights=vol[bon]) / b.TARGET[geo]
        row.append(f"{geo} de {r.min():.6f} à {r.max():.6f} (écart max {abs(r - 1).max():.1e})")
    print(f"battement {t:2d} : {len(u)} cubes de côté 1/8, {cnt[0]} cellules chacun ; " + " ; ".join(row))
