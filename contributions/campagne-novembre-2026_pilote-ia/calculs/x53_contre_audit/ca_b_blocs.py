#!/usr/bin/env python3
"""Test de l'explication « miroirs » (ajout d) : au battement 18, cubes de la maille (côté 1/64) regroupés en blocs
1×1×1, 2×1×1, 2×2×1, 2×2×2 alignés, et 2×2×2 décalés d'un cube. Usage : python3 -I ca_b_blocs.py > ca_b_blocs.out"""
import sys, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x"]; sp.loader.exec_module(b)
t = 18; m = 64
C, d = b.build(t)[t]
P, V, E, edges, interior, fmax, euler, deg, n = b.topo(C)
c = (C.sum(1) // 4) // (b.S // m)
for geo in ("sphère", "hyperbolique"):
    eps, part, vol = b.regge(P, V, E, edges, interior, geo)
    print(f"{geo}, battement {t}, cubes de côté 1/{m} :")
    for nom, (sx, sy, sz), off in (("1×1×1", (1, 1, 1), 0), ("2×1×1", (2, 1, 1), 0), ("1×2×1", (1, 2, 1), 0), ("2×2×1", (2, 2, 1), 0),
                                   ("2×2×2 aligné", (2, 2, 2), 0), ("2×2×2 décalé", (2, 2, 2), 1)):
        q = (c + off) // np.array([sx, sy, sz])
        code = q[:, 0] + 1000 * (q[:, 1] + 1000 * q[:, 2])
        u, inv, cnt = np.unique(code, return_inverse=True, return_counts=True)
        full = cnt == 6 * sx * sy * sz
        # blocs entiers, loin du bord (au moins deux cubes de chaque face, en coordonnées de grille)
        lo = np.bincount(inv, weights=c[:, 2]) / cnt
        ok = full.copy()
        mn = np.full(len(u), 1e9); mx = np.full(len(u), -1e9)
        for k, f in enumerate((c[:, 2], c[:, 1] - c[:, 2], c[:, 0] - c[:, 1], m - 1 - c[:, 0])):
            np.minimum.at(mn, inv, f)
        ok &= mn >= 2
        r = np.bincount(inv, weights=part)[ok] / np.bincount(inv, weights=vol)[ok] / b.TARGET[geo]
        print(f"   {nom:14s} blocs {ok.sum():6d} ; rapport de {r.min():.6f} à {r.max():.6f} ; plus grand écart à 1 : {abs(r - 1).max():.2e}")
