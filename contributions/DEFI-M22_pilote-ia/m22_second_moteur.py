#!/usr/bin/env python3
"""DEFI-M22 : seconde implémentation des mesures, sans code commun avec m22_loi_jointe.py pour les comptages.

Matrice d'adjacence creuse (scipy) : d = somme des lignes, t = diag(A^3)/2, voisins communs = (A @ A) sur les arêtes.
Fraction forcée recalculée par la condition équivalente 2 t_v < 3 d_v (pour t, d entiers : t < ceil(3d/2) <=> 2t < 3d).
Compare F_dt, C3_sommets, B_r, F6 à m22_loi_jointe.json (tolérance 1e-12). Graphes régénérés par le moteur canonique.
"""
import importlib.util, json, pathlib, sys
import numpy as np, scipy.sparse as sp

ICI = pathlib.Path(__file__).resolve().parent
MOTEUR = ICI.parent.parent / "corpus" / "03_scripts" / "SCRIPTS DIVERS BLOB" / "blob engine.py"
spec = importlib.util.spec_from_file_location("blob_engine", MOTEUR)
be = importlib.util.module_from_spec(spec); sys.modules["blob_engine"] = be; spec.loader.exec_module(be)


def gini_paires(x):  # définition directe : sum |xi - xj| / (2 n^2 mu)
    x = np.asarray(x, float); n = len(x)
    return float(np.abs(x[:, None] - x[None, :]).sum() / (2 * n * n * x.mean()))


def mesures(nbr, deg, N):
    rows = np.repeat(np.arange(N), deg); cols = np.concatenate([nbr[u, :deg[u]] for u in range(N)])
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N))
    A = ((A + A.T) > 0).astype(np.int64); A.setdiag(0); A.eliminate_zeros()
    d = np.asarray(A.sum(1)).ravel()
    A2 = A @ A
    t = np.asarray((A2.multiply(A)).sum(1)).ravel() // 2
    C = A2.multiply(A).tocoo()                       # voisins communs sur chaque arête (les deux sens)
    bad = C.row[C.data < 3]
    # arêtes à 0 voisin commun : absentes de C (multiply supprime les zéros) -> les retrouver dans A
    Acoo = A.tocoo(); M = A2.multiply(A).tocsr()
    zero = np.asarray(M[Acoo.row, Acoo.col]).ravel() == 0
    se = np.zeros(N, bool); se[bad] = True; se[Acoo.row[zero]] = True
    nz = d > 0
    force = nz & (2 * t < 3 * d)
    r = 2 * t[nz] / d[nz]
    Br = max(0.0, 1 - np.sqrt(r.mean() * (1 - gini_paires(r)) / 3))
    return {"F_dt": float(force.mean()), "C3_sommets": float(se.mean()), "B_r": float(Br), "F6": float((t < 6).mean())}


def main():
    ref = json.load(open(ICI / "m22_loi_jointe.json")); ecart = 0.0; n = 0
    for b in ref:
        f = be.build_blob if b["modele"] == "blob" else be.build_rgg
        _, nbr, deg = f(b["N"], seed=b["graine"], kappa=b["kappa"])
        m = mesures(nbr, deg, b["N"])
        e = max(abs(m[k] - b[k]) for k in m); ecart = max(ecart, e); n += 1
        print(f"κ={b['kappa']:4} N={b['N']} s={b['graine']} {b['modele']:4s} écart max {e:.1e}", flush=True)
    print(f"{n} configurations, écart maximal {ecart:.1e}")
    print("ACCORD" if ecart < 1e-12 else "DÉSACCORD")


if __name__ == "__main__":
    main()
