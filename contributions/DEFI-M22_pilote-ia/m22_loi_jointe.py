#!/usr/bin/env python3
"""DEFI-M22 (RO-08) : la loi jointe (degré, triangles) par sommet force-t-elle > 50 % de violations de (C3) à κ = 14 ?

Contribution du pilote IA du laboratoire (Claude, Anthropic), 18 décembre 2026.
Critère déposé avant la mesure : https://github.com/BlobPrinciple/The-blob-Principle/issues/62#issuecomment-7835472253

[T] Si toutes les arêtes de v vérifient (C3), le link L(v) (sommets : les d_v voisins ; arêtes : les t_v triangles
contenant v) a un degré minimum >= 3 (deg_{L(v)}(w) = voisins communs de v et w), donc d_v >= 4 et t_v >= ceil(3 d_v / 2).
Réciproque (optimalité) : pour d >= 4 et ceil(3d/2) <= t <= d(d-1)/2, il existe un graphe à d sommets, t arêtes,
degré minimum >= 3 (construction vérifiée ici par `realisabilite`). Fraction forcée : F_dt = part des sommets non
isolés avec t_v < ceil(3 d_v / 2). Variante deux nombres : lemme de DEFI-M21 sur r_v = 2 t_v / d_v, m = 3.
Configurations : celles de contributions/DEFI-M21_pilote-ia/m21_borne.py (même moteur, mêmes graines).
"""
import importlib.util, json, pathlib, sys, time
import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
MOTEUR = ICI.parent.parent / "corpus" / "03_scripts" / "SCRIPTS DIVERS BLOB" / "blob engine.py"
spec = importlib.util.spec_from_file_location("blob_engine", MOTEUR)
be = importlib.util.module_from_spec(spec); sys.modules["blob_engine"] = be; spec.loader.exec_module(be)

KAPPAS = (6.6, 10.0, 14.0)
TAILLES = (1000, 2000)
GRAINES = range(4)


def gini(x):
    x = np.sort(np.asarray(x, float)); n = len(x)
    if x.sum() == 0:
        return 0.0
    c = np.arange(1, n + 1)
    return float(2 * np.sum(c * x) / (n * x.sum()) - (n + 1) / n)


def link_min3(d):
    """Graphe à d sommets, ceil(3d/2) arêtes, degré minimum >= 3 (d >= 4)."""
    if d % 2 == 0:
        E = {tuple(sorted((i, (i + 1) % d))) for i in range(d)} | {tuple(sorted((i, (i + d // 2) % d))) for i in range(d)}
        return E
    H = link_min3(d - 1)                     # 3-régulier sur d - 1 sommets
    a, b = sorted(H)[0]; c = next(x for x in range(d - 1) if x not in (a, b))
    return (H - {(a, b)}) | {(a, d - 1), (b, d - 1), (c, d - 1)}


def realisabilite(dmax=40):
    """Vérifie, pour 4 <= d <= dmax, la construction (degré min >= 3, ceil(3d/2) arêtes) ; l'ajout d'arêtes jusqu'à
    d(d-1)/2 garde le degré minimum, donc tout t de l'intervalle est réalisé."""
    for d in range(4, dmax + 1):
        E = link_min3(d)
        deg = np.zeros(d, int)
        for u, v in E:
            assert u != v; deg[u] += 1; deg[v] += 1
        assert len(E) == -(-3 * d // 2), (d, len(E)); assert deg.min() >= 3, d
    return True


def bilan(nbr, deg, N):
    adj = [set(int(x) for x in nbr[u, :deg[u]]) for u in range(N)]
    d = np.array([len(a) for a in adj])
    t = np.array([sum(len(adj[a] & s) for a in s) // 2 for s in adj])
    se = np.zeros(N, bool)
    for u in range(N):
        for v in adj[u]:
            if v > u and len(adj[u] & adj[v]) < 3:
                se[u] = se[v] = True
    iso = d == 0
    seuil = -(-3 * d // 2)                    # ceil(3d/2)
    force = (~iso) & (t < seuil)
    nz = ~iso
    r = 2 * t[nz] / d[nz]
    rbar = r.mean(); Gr = gini(r)
    Br = max(0.0, 1 - np.sqrt(rbar * (1 - Gr) / 3))
    nonforce_viol = se & ~force               # violateurs que (d, t) ne certifie pas
    return {"N": N, "F_dt": float(force.mean()), "C3_sommets": float(se.mean()), "isoles": float(iso.mean()),
            "F6": float((t < 6).mean()), "rbar": float(rbar), "G_r": Gr, "B_r": float(Br),
            "F_r3": float((r < 3).mean() * nz.mean()),
            "nonforce_viol": float(nonforce_viol.mean()),
            "inclusion_ok": bool(np.all(se[force])),   # tout sommet certifié viole bien (C3)
            "tbar": float(t.mean()), "dbar": float(d.mean())}


def main():
    print("réalisabilité (d = 4 à 40) :", realisabilite(40), flush=True)
    res = []; out = ICI / "m22_loi_jointe.json"
    for kap in KAPPAS:
        for N in TAILLES:
            for s in GRAINES:
                for nom, f in (("blob", be.build_blob), ("rgg", be.build_rgg)):
                    t0 = time.time()
                    _, nbr, deg = f(N, seed=s, kappa=kap)
                    b = bilan(nbr, deg, N); b.update(modele=nom, kappa=kap, graine=s); res.append(b)
                    print(f"κ={kap:4} N={N} s={s} {nom:4s} F_dt={b['F_dt']:.3f} C3s={b['C3_sommets']:.3f} "
                          f"F6={b['F6']:.3f} B_r={b['B_r']:.3f} rbar={b['rbar']:.2f} G_r={b['G_r']:.3f} "
                          f"non-certifiés={b['nonforce_viol']:.3f} iso={b['isoles']:.3f} ok={b['inclusion_ok']} "
                          f"({time.time()-t0:.0f}s)", flush=True)
                json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
