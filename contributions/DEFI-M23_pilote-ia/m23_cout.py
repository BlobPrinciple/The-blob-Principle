#!/usr/bin/env python3
"""DEFI-M23 (RO-08) : bornes sur le coût minimal K (changements d'arêtes) vers (C1) et (C3) partout.

Contribution du pilote IA du laboratoire (Claude, Anthropic), 25 décembre 2026.
Critère déposé avant la mesure : https://github.com/BlobPrinciple/The-blob-Principle/issues/65#issuecomment-8061539066

(C1) d_v >= 4 ; (C3) toute arête dans >= 3 triangles. K = minimum, sur les graphes G' à N sommets vérifiant (C1)
et (C3), de |E(G) Δ E(G')|.
(B1) borne de pavage LB = ½ ν_w (couplage de poids maximal : arêtes violant (C3) de poids 1, sommet v de degré < 4
     relié à un jumeau, poids 4 − d_v).
(B2) D = Σ max(0, ceil(3d/2) − t) ; K >= D / max(4, 3 Δ_f − 5) ; famille explicite K = 1, D = 2 ceil(m/2).
(B3) UB : 4 pivots (sommets de plus haut degré) reliés à tous ; coût = arêtes manquantes ; vérifié.
Configurations : celles de contributions/DEFI-M22_pilote-ia/m22_loi_jointe.py (même moteur, mêmes graines).
"""
import importlib.util, json, pathlib, sys, time, random
import numpy as np
import networkx as nx

ICI = pathlib.Path(__file__).resolve().parent
MOTEUR = ICI.parent.parent / "corpus" / "03_scripts" / "SCRIPTS DIVERS BLOB" / "blob engine.py"
spec = importlib.util.spec_from_file_location("blob_engine", MOTEUR)
be = importlib.util.module_from_spec(spec); sys.modules["blob_engine"] = be; spec.loader.exec_module(be)

KAPPAS = (6.6, 10.0, 14.0)
TAILLES = (1000, 2000)
GRAINES = range(4)


def seuil(d):
    return -(-3 * d // 2)


def deficit_D(adj):
    D = 0
    for s in adj:
        t = sum(len(adj[a] & s) for a in s) // 2
        D += max(0, seuil(len(s)) - t)
    return D


def viole(adj):
    """Vrai si (C1) ou (C3) échoue quelque part."""
    for u, s in enumerate(adj):
        if len(s) < 4:
            return True
        for v in s:
            if v > u and len(s & adj[v]) < 3:
                return True
    return False


def borne_pavage(adj):
    N = len(adj)
    H = nx.Graph()
    nB = 0
    for u in range(N):
        for v in adj[u]:
            if v > u and len(adj[u] & adj[v]) < 3:
                H.add_edge(u, v, weight=1); nB += 1
    nL = 0
    for v in range(N):
        if len(adj[v]) < 4:
            H.add_edge(v, ("jumeau", v), weight=4 - len(adj[v])); nL += 1
    M = nx.max_weight_matching(H, maxcardinality=False)
    w = sum(H[a][b]["weight"] for a, b in M)
    return w / 2, nB, nL, len(M)


def borne_pivots(adj, verifier=True):
    N = len(adj)
    d = np.array([len(s) for s in adj])
    piv = [int(x) for x in np.argsort(-d, kind="stable")[:4]]
    cout = 0
    new = [set(s) for s in adj]
    for h in piv:
        for x in range(N):
            if x != h and x not in new[h]:
                new[h].add(x); new[x].add(h); cout += 1
    ok = (not viole(new)) if verifier else None
    return cout, ok


def famille(mmax=40):
    """G' = C_m ∨ ({u,w} ⊔ {y,z}) vérifie (C1), (C3) ; G = G' − uw : K = 1, D = 2 ceil(m/2)."""
    out = []
    for m in range(4, mmax + 1):
        n = m + 4; u, w, y, z = m, m + 1, m + 2, m + 3
        adj = [set() for _ in range(n)]
        def e(a, b): adj[a].add(b); adj[b].add(a)
        for i in range(m):
            e(i, (i + 1) % m)
            for h in (u, w, y, z):
                e(i, h)
        e(u, w); e(y, z)
        assert not viole(adj), m
        adj[u].discard(w); adj[w].discard(u)
        assert viole(adj), m
        D = deficit_D(adj)
        assert D == 2 * (-(-m // 2)), (m, D)
        out.append({"m": m, "D": D, "K": 1, "Delta_f": max(len(x) for x in [adj[i] for i in range(n)] + [adj[u] | {w}])})
    return out


def test_pas(essais=20000, seed=1):
    """Vérifie : un retrait réduit D d'au plus 4 ; un ajout uw (c voisins communs) d'au plus max(0, 3c − 2)."""
    rng = random.Random(seed); pire_r = -99; pire_a = -99
    for _ in range(essais):
        n = rng.randint(5, 12); p = rng.random()
        adj = [set() for _ in range(n)]
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < p:
                    adj[a].add(b); adj[b].add(a)
        a, b = rng.sample(range(n), 2)
        D0 = deficit_D(adj)
        if b in adj[a]:
            adj[a].discard(b); adj[b].discard(a)
            pire_r = max(pire_r, D0 - deficit_D(adj))
        else:
            c = len(adj[a] & adj[b])
            adj[a].add(b); adj[b].add(a)
            r = D0 - deficit_D(adj)
            assert r <= max(0, 3 * c - 2), (r, c)
            pire_a = max(pire_a, r - max(0, 3 * c - 2))
    assert pire_r <= 4
    return {"pire_reduction_retrait": pire_r, "pire_ecart_ajout_a_la_borne": pire_a}


def borne_combinee(adj, D):
    """[T] K >= min_{Δ>=4} max(D/(3Δ - 5), ½ Σ (d_v - Δ)+) : un graphe final de degré max Δ exige ces retraits."""
    d = np.array([len(s) for s in adj]); best = None
    for De in range(4, int(d.max()) + 2):
        v = max(D / (3 * De - 5), 0.5 * np.maximum(0, d - De).sum())
        best = v if best is None else min(best, v)
    return float(best)


def bilan(nbr, deg, N):
    adj = [set(int(x) for x in nbr[u, :deg[u]]) for u in range(N)]
    E = sum(len(s) for s in adj) // 2
    D = deficit_D(adj)
    LB, nB, nL, nM = borne_pavage(adj)
    UB, ok = borne_pivots(adj)
    walkup = max(0, 4 * N - 10 - E)
    comb = borne_combinee(adj, D)
    d = np.array([len(x) for x in adj])
    plafond = 0.5 * (N // 2 + np.maximum(0, 4 - d).sum())
    return {"N": N, "E": E, "D": D, "D_N": D / N, "LB": LB, "LB_N": LB / N, "UB": UB, "UB_N": UB / N,
            "UB_ok": ok, "Walkup": walkup, "Walkup_N": walkup / N, "nB": nB, "nL": nL, "couplage": nM,
            "UB_sur_LB": UB / LB if LB else None,
            "B2_combinee_N": comb / N, "plafond_B1_N": float(plafond) / N, "dmax": int(d.max())}


def main():
    t0 = time.time()
    fam = famille(40); print("famille B2 vérifiée m = 4 à 40 (K = 1, D = 2⌈m/2⌉)", flush=True)
    tp = test_pas(); print("test des pas :", tp, f"({time.time()-t0:.0f}s)", flush=True)
    res = []; out = ICI / "m23_cout.json"
    for kap in KAPPAS:
        for N in TAILLES:
            for s in GRAINES:
                for nom, f in (("blob", be.build_blob), ("rgg", be.build_rgg)):
                    t1 = time.time()
                    _, nbr, deg = f(N, seed=s, kappa=kap)
                    b = bilan(nbr, deg, N); b.update(modele=nom, kappa=kap, graine=s); res.append(b)
                    print(f"κ={kap:4} N={N} s={s} {nom:4s} D/N={b['D_N']:.3f} LB/N={b['LB_N']:.3f} "
                          f"UB/N={b['UB_N']:.3f} ok={b['UB_ok']} Walkup/N={b['Walkup_N']:.3f} nB={b['nB']} "
                          f"nL={b['nL']} UB/LB={b['UB_sur_LB']:.2f} B2c/N={b['B2_combinee_N']:.3f} plafond/N={b['plafond_B1_N']:.3f} dmax={b['dmax']} ({time.time()-t1:.0f}s)", flush=True)
                    json.dump({"famille": fam, "test_pas": tp, "configs": res}, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
