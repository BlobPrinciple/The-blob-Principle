#!/usr/bin/env python3
"""DEFI-M21 — seconde implémentation, sans code commun avec m21_borne.py pour les mesures.

1. Lemme vérifié exhaustivement sur tous les multi-ensembles d'entiers 0..9 de taille 1 à 6, seuils m = 1..9,
   Gini par double somme directe (et non par la formule triée).
2. Mesures refaites par matrices creuses (voisins communs = (A @ A) restreint aux arêtes), Gini par histogramme
   des valeurs entières, sur les configurations N = 1 000 (même moteur, même graine : la génération n'est pas
   indépendante, seules les mesures le sont), comparées à m21_borne.json.
"""
import importlib.util, itertools, json, pathlib, sys
import numpy as np
import scipy.sparse as sp

ICI = pathlib.Path(__file__).resolve().parent


def gini_hist(x):
    x = np.asarray(x, np.int64); v, n = np.unique(x, return_counts=True)
    tot = len(x); mu = x.mean()
    if mu == 0:
        return 0.0
    D = np.abs(v[:, None] - v[None, :]) * n[:, None] * n[None, :]
    return float(D.sum() / (2 * tot * tot * mu))


def lemme_exhaustif():
    pires = 1.0; nb = 0
    for n in range(1, 7):
        for x in itertools.combinations_with_replacement(range(10), n):
            x = np.array(x)
            if x.sum() == 0:
                continue
            mu = x.mean(); G = float(np.abs(x[:, None] - x[None, :]).sum() / (2 * n * n * mu))
            for m in range(1, 10):
                a = (x < m).mean(); b = 1 - np.sqrt(mu * (1 - G) / m)
                pires = min(pires, a - b); nb += 1
    return nb, pires


def mesures(nbr, deg, N):
    r = np.repeat(np.arange(N), deg); c = np.concatenate([nbr[u, :deg[u]] for u in range(N)])
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N)); A = ((A + A.T) > 0).astype(np.int64)
    C = (A @ A).multiply(A).tocoo()
    m = C.row < C.col
    cc = np.zeros(int(sp.triu(A, 1).nnz), np.int64)
    U = sp.triu(A, 1).tocoo(); cle = U.row.astype(np.int64) * N + U.col
    ordre = np.argsort(cle); pos = np.searchsorted(cle[ordre], C.row[m].astype(np.int64) * N + C.col[m])
    cc[ordre[pos]] = C.data[m]
    t = np.asarray((A @ A).multiply(A).sum(axis=1)).ravel() // 2
    tbar = t.mean(); cbar = cc.mean(); Gs = gini_hist(t); Ga = gini_hist(cc)
    return {"G_s": Gs, "G_a": Ga, "B_s": max(0, 1 - np.sqrt(tbar * (1 - Gs) / 6)),
            "B_a": max(0, 1 - np.sqrt(cbar * (1 - Ga) / 3)), "F6": float((t < 6).mean()),
            "C3_aretes": float((cc < 3).mean()), "tbar": float(tbar), "cbar": float(cbar)}


def main():
    nb, pire = lemme_exhaustif()
    print(f"Lemme : {nb} cas, min(a - borne) = {pire:.6f} -> {'OK' if pire >= -1e-12 else 'ÉCHEC'}")
    MOTEUR = ICI.parent.parent / "corpus" / "03_scripts" / "SCRIPTS DIVERS BLOB" / "blob engine.py"
    spec = importlib.util.spec_from_file_location("blob_engine", MOTEUR)
    be = importlib.util.module_from_spec(spec); sys.modules["blob_engine"] = be; spec.loader.exec_module(be)
    ref = json.load(open(ICI / "m21_borne.json"))
    emax = 0.0; ncmp = 0; sortie = []
    for r in ref:
        if r["N"] != 1000:
            continue
        f = be.build_blob if r["modele"] == "blob" else be.build_rgg
        _, nbr, deg = f(r["N"], seed=r["graine"], kappa=r["kappa"])
        q = mesures(nbr, deg, r["N"])
        for k, v in q.items():
            emax = max(emax, abs(v - r[k])); ncmp += 1
        q.update(modele=r["modele"], kappa=r["kappa"], graine=r["graine"]); sortie.append(q)
        print(f"κ={r['kappa']} s={r['graine']} {r['modele']:4s} B_s={q['B_s']:.4f} B_a={q['B_a']:.4f} G_a={q['G_a']:.4f}", flush=True)
    json.dump(sortie, open(ICI / "m21_second_moteur.json", "w"), indent=1)
    print(f"{ncmp} comparaisons, écart maximal {emax:.2e}")
    print("ACCORD" if emax < 1e-9 and pire >= -1e-12 else "DÉSACCORD")


if __name__ == "__main__":
    main()
