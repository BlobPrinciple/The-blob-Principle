#!/usr/bin/env python3
"""X-53, contre-audit : autres rayons et autre centre de carte, avec mon moteur ca_b.py (pas le code du pilote).
Régions : règle de sélection de ca_b (c2 ≥ 1, c1 − c2 ≥ 2, c0 − c1 ≥ 2, c0 ≤ m − 2).
Usage : python3 -I ca_echelles.py > ca_echelles.out"""
import sys, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "18"]; sp.loader.exec_module(b)
print("python3 -I ca_echelles.py")
data = b.build(18)
BAR = b.BARY.copy(); ORIG = np.zeros(3)
CAS = [("sphère", 1.0, BAR, "barycentre"), ("hyperbolique", 1.2, BAR, "barycentre"),
       ("sphère", 2.0, ORIG, "sommet (0, 0, 0)"), ("hyperbolique", 2.0, ORIG, "sommet (0, 0, 0)")]
ec = {}
for t in (15, 18):
    C, d = data[t]
    P, V, E, edges, interior, *_ = b.topo(C)
    for geo, a, ctrc, nom in CAS:
        b.A = a; b.BARY = ctrc
        eps, part, vol = b.regge(P, V, E, edges, interior, geo)
        cible = (3 if geo == "sphère" else -3) / a ** 2
        for m in (16, 32):
            if t == 15 and m == 32: continue
            cote = b.S // m
            c = (C.sum(1) // 4) // cote
            bon = (c[:, 2] >= 1) & (c[:, 1] - c[:, 2] >= 2) & (c[:, 0] - c[:, 1] >= 2) & (c[:, 0] <= m - 2)
            code = c[:, 0] + m * (c[:, 1] + m * c[:, 2])
            u, inv, cnt = np.unique(code[bon], return_inverse=True, return_counts=True)
            r = np.bincount(inv, weights=part[bon]) / np.bincount(inv, weights=vol[bon]) / cible
            ctr = (np.stack([u % m, (u // m) % m, u // (m * m)], 1) + 0.5) / m - ctrc / b.S
            dmax = np.sqrt((ctr ** 2).sum(1)).max()
            e = abs(r - 1).max(); ec[(geo, a, nom, t, m)] = e
            print(f"{geo:>12s} rayon {a:3.1f} centre {nom:>16s} battement {t} côté 1/{m} : {len(u)} régions de {cnt[0]} cellules ; "
                  f"{r.min():.6f} à {r.max():.6f}, moyen {r.mean():.6f} ; écart max {e:.2e} ; distance max {dmax:.3f}")
print("Rapport des écarts maximaux, côté 1/16, battement 15 sur battement 18 :")
for geo, a, ctrc, nom in CAS:
    print(f"   {geo}, rayon {a:g}, centre {nom} : {ec[(geo, a, nom, 15, 16)] / ec[(geo, a, nom, 18, 16)]:.3f}")
