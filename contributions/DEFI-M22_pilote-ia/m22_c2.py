#!/usr/bin/env python3
"""DEFI-M22, comparaison ajoutée après la mesure principale (non prévue au critère déposé) : fraction de sommets
certifiés par (C2) t_v >= 3 d_v - 6 (RO-08, NOTE.md, § Conditions nécessaires utilisées), autre condition
nécessaire, elle aussi fonction du seul couple (d_v, t_v). Comptages par la seconde implémentation (scipy)."""
import json, pathlib
import numpy as np
from m22_second_moteur import be, sp
ICI = pathlib.Path(__file__).resolve().parent
out = []
for k in (6.6, 10.0, 14.0):
    for N in (1000, 2000):
        for s in range(4):
            for mod, f in (("blob", be.build_blob), ("rgg", be.build_rgg)):
                _, nbr, deg = f(N, seed=s, kappa=k)
                rows = np.repeat(np.arange(N), deg); cols = np.concatenate([nbr[u, :deg[u]] for u in range(N)])
                A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N))
                A = ((A + A.T) > 0).astype(np.int64); A.setdiag(0); A.eliminate_zeros()
                d = np.asarray(A.sum(1)).ravel(); t = np.asarray(((A @ A).multiply(A)).sum(1)).ravel() // 2
                nz = d > 0
                c2 = float((nz & (t < 3 * d - 6)).mean()); c12 = float((nz & ((t < 3 * d - 6) | (d < 4))).mean()); c3dt = float((nz & (2 * t < 3 * d)).mean())
                out.append({"modele": mod, "kappa": k, "N": N, "graine": s, "F_C2": c2, "F_C1_ou_C2": c12, "F_dt": c3dt})
                print(f"κ={k:4} N={N} s={s} {mod:4s} F_C2={c2:.3f} F_C1ouC2={c12:.3f} F_dt={c3dt:.3f}", flush=True)
json.dump(out, open(ICI / "m22_c2.json", "w"), indent=1)
