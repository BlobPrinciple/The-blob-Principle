#!/usr/bin/env python3
"""DEFI-M23 : seconde implémentation indépendante des mesures de m23_cout.py.

Triangles et voisins communs par algèbre creuse (A², A ∘ A²) ; couplage de poids maximal par programme linéaire
en nombres entiers (scipy.optimize.milp, HiGHS) au lieu de l'algorithme d'Edmonds de networkx ; coût des pivots par
comptage matriciel. Seule la génération des graphes (moteur canonique) est commune. Dernière ligne : ACCORD ou DÉSACCORD.
"""
import json, pathlib, sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from m23_cout import be, KAPPAS, TAILLES, GRAINES   # seulement le moteur et la grille


def mesures(nbr, deg, N):
    rows = np.repeat(np.arange(N), deg); cols = np.concatenate([nbr[u, :deg[u]] for u in range(N)])
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N)); A = ((A + A.T) > 0).astype(np.int64)
    A.setdiag(0); A.eliminate_zeros()
    d = np.asarray(A.sum(1)).ravel()
    A2 = A @ A
    t = np.asarray((A2.multiply(A)).sum(1)).ravel() // 2
    D = int(np.maximum(0, -(-3 * d // 2) - t).sum())
    C = A2.multiply(A).tocoo()                           # voisins communs sur chaque arête
    m = C.row < C.col
    u, v, c = C.row[m], C.col[m], np.asarray(C.data[m]).astype(int)
    # arêtes avec 0 voisin commun absentes de C : les ajouter
    Au = sp.triu(A, 1).tocoo()
    cle = set(zip(u.tolist(), v.tolist()))
    zu = [a for a, b in zip(Au.row, Au.col) if (a, b) not in cle]; zv = [b for a, b in zip(Au.row, Au.col) if (a, b) not in cle]
    bu = np.concatenate([u[c < 3], np.array(zu, int)]); bv = np.concatenate([v[c < 3], np.array(zv, int)])
    nB = len(bu)
    L = np.where(d < 4)[0]; nL = len(L)
    # variables : nB arêtes (poids 1) + nL boucles-jumeaux (poids 4 - d)
    nv = nB + nL
    w = np.concatenate([np.ones(nB), 4 - d[L]]).astype(float)
    ri = np.concatenate([bu, bv, L]); ci = np.concatenate([np.arange(nB), np.arange(nB), nB + np.arange(nL)])
    M = sp.csr_matrix((np.ones(len(ri)), (ri, ci)), shape=(N, nv))
    r = milp(-w, constraints=LinearConstraint(M, -np.inf, 1), integrality=np.ones(nv), bounds=Bounds(0, 1))
    assert r.status == 0, r.message
    LB = round(-r.fun) / 2
    piv = np.argsort(-d, kind="stable")[:4]
    manq = 0
    Ad = A.toarray().astype(bool)
    for i, h in enumerate(piv):
        lig = Ad[h].copy(); lig[h] = True
        for g in piv[:i]:
            lig[g] = True                                   # arête pivot–pivot déjà comptée
        manq += int((~lig).sum())
    return {"D": D, "LB": LB, "UB": manq, "nB": nB, "nL": nL}


def main():
    ref = json.load(open(ICI / "m23_cout.json"))["configs"]
    i = 0; ok = True
    for kap in KAPPAS:
        for N in TAILLES:
            for s in GRAINES:
                for nom, f in (("blob", be.build_blob), ("rgg", be.build_rgg)):
                    _, nbr, deg = f(N, seed=s, kappa=kap)
                    b = mesures(nbr, deg, N); a = ref[i]; i += 1
                    acc = all(b[k] == a[k] for k in ("D", "LB", "UB", "nB", "nL"))
                    ok &= acc
                    print(f"κ={kap:4} N={N} s={s} {nom:4s} D={b['D']} LB={b['LB']} UB={b['UB']} nB={b['nB']} nL={b['nL']} "
                          f"{'=' if acc else 'ÉCART ' + str({k: a[k] for k in ('D','LB','UB','nB','nL')})}", flush=True)
    print("ACCORD" if ok else "DÉSACCORD")


if __name__ == "__main__":
    main()
