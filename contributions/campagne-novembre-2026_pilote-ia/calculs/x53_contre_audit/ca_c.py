#!/usr/bin/env python3
"""X-53, contre-audit indépendant, partie C : la loi du soutien sur la trame, sans le code du pilote.
Réutilise seulement mon moteur ca_b.py (trame, topologie, angles dièdres par Cayley–Menger).
Usage : python3 -I ca_c.py > ca_c.out"""
import sys, math, importlib.util, pathlib
import numpy as np
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location("b", pathlib.Path(__file__).resolve().parent / "ca_b.py")
b = importlib.util.module_from_spec(sp); sys.argv = ["x", "15"]; sp.loader.exec_module(b)
DEG = 180 / math.pi
PAIRS = b.PAIRS                                   # (01, 02, 03, 12, 13, 23)
NOM = ["x0x1", "x0x2", "x0x3", "x1x2", "x1x3", "x2x3"]
CLASSE = {0: "G8", 5: "G8", 3: "G4", 1: "D4", 4: "D4", 2: "D6"}   # grille 8, grille 4, diagonale de face 4, grande diagonale 6


def cellule(u, v):
    """Longueurs f(4)=1, f(8)=u, f(6)=v, dans l'ordre PAIRS ; rend angles (6,) et volume, ou None."""
    L = np.array([[u, 1, v, 1, 1, u]], float)
    D = np.zeros((4, 4))
    for k, (i, j) in enumerate(PAIRS):
        D[i, j] = D[j, i] = L[0, k] ** 2
    CM = np.ones((5, 5)); CM[0, 0] = 0; CM[1:, 1:] = D
    if np.linalg.det(CM) <= 0:
        return None
    ang, vol = b.dihedral_cm(L)
    return ang[0], vol[0]


def deficits(u, v):
    r = cellule(u, v)
    if r is None:
        return None
    a, vol = r
    return {"soutien 8": 2 * math.pi - 8 * a[0], "soutien 4, grille": 2 * math.pi - 4 * a[3],
            "soutien 4, diagonale": 2 * math.pi - 4 * a[1], "soutien 6": 2 * math.pi - 6 * a[2]}, vol, a


def vect(U, W):
    """Version vectorisée : rend (pire déficit, volume) pour des tableaux de u et v ; inf où le tétraèdre n'existe pas."""
    U = np.asarray(U, float).ravel(); W = np.asarray(W, float).ravel()
    one = np.ones_like(U)
    L = np.stack([U, one, W, one, one, U], 1)
    D = np.zeros((len(U), 4, 4))
    for k, (i, j) in enumerate(PAIRS):
        D[:, i, j] = D[:, j, i] = L[:, k] ** 2
    CM = np.ones((len(U), 5, 5)); CM[:, 0, 0] = 0; CM[:, 1:, 1:] = D
    ex = np.linalg.det(CM) > 0
    p = np.full(len(U), np.inf); vol = np.zeros(len(U))
    if ex.any():
        a, v = b.dihedral_cm(L[ex])
        dd = np.stack([2 * math.pi - 8 * a[:, 0], 2 * math.pi - 4 * a[:, 3], 2 * math.pi - 4 * a[:, 1], 2 * math.pi - 6 * a[:, 2]], 1)
        p[ex] = abs(dd).max(1); vol[ex] = v
    return p, vol


def pire(d):
    return max(abs(x) for x in d.values())


def somme(u, v, d):
    return 2 * u * d["soutien 8"] / 8 + d["soutien 4, grille"] / 4 + 2 * d["soutien 4, diagonale"] / 4 + v * d["soutien 6"] / 6


def ecrit(d):
    return " ; ".join(f"{k} : {x * DEG:+.2f}°" for k, x in d.items())


def main():
    print("python3 -I ca_c.py")
    data = b.build(15)
    # (a) et question 2 : soutiens selon la place, et places sous lesquelles chaque fil intérieur est vu
    print("\n(a) Soutien de chaque fil selon sa place ; places sous lesquelles chaque fil intérieur est vu")
    for t in (9, 12, 15):
        C, d = data[t]
        P, V, E, edges, interior, *_ = b.topo(C)
        sout = np.bincount(E.ravel(), minlength=len(edges))
        ok = interior[E].all(1)
        motifs, cnt = np.unique(sout[E[ok]], axis=0, return_counts=True)
        print(f" battement {t} : {ok.sum()} cellules aux six fils intérieurs ; motifs (x0x1, x0x2, x0x3, x1x2, x1x3, x2x3) :",
              {tuple(int(x) for x in m): int(c) for m, c in zip(motifs, cnt)})
        # pour chaque fil intérieur, l'ensemble des classes de place, sur TOUTES ses cellules
        cl = np.array([CLASSE[k] for k in range(6)])
        vu = {}
        for k in range(6):
            for e in E[:, k]:
                if interior[e]:
                    vu.setdefault(int(e), set()).add(cl[k])
        mix = {}
        for e, s in vu.items():
            key = (int(sout[e]), "+".join(sorted(s)))
            mix[key] = mix.get(key, 0) + 1
        print(f"   fils intérieurs, (soutien, classes de place vues) : {dict(sorted(mix.items()))}")
    # (c) fils égaux
    d, vol, a = deficits(1.0, 1.0)
    print("\n(c) Fils égaux :", ecrit(d))
    # (b) minimax sans seuil de volume : grille grossière, puis raffinements successifs
    print("\n(b) Plus petit « plus grand déficit », sans seuil de volume (existence : déterminant de Cayley–Menger > 0)")
    us = np.linspace(0.002, 2.5, 1250); vs = np.linspace(0.002, 3.5, 1750)
    UU, WW = np.meshgrid(us, vs, indexing="ij")
    p, vol = vect(UU, WW)
    ex = np.isfinite(p); i = np.argmin(p)
    best = (p[i], (UU.ravel()[i], WW.ravel()[i]))
    print(f"   grille 1250 × 1750 : {ex.sum()} couples où le tétraèdre existe ; meilleur {best[0] * DEG:.3f}° en u = {best[1][0]:.4f}, v = {best[1][1]:.4f}")
    print("   meilleur « plus grand déficit » parmi les couples de volume ≤ V :")
    for V in (1e-6, 1e-4, 1e-3, 1e-2, 0.03, 0.05, 0.08):
        m = ex & (vol <= V)
        print(f"     V = {V:g} : {m.sum()} couples ; meilleur {p[m].min() * DEG:.2f}°" if m.any() else f"     V = {V:g} : aucun couple")
    (u0, v0), h = best[1], 0.004
    for _ in range(25):
        A_, B_ = np.meshgrid(np.linspace(u0 - h, u0 + h, 41), np.linspace(v0 - h, v0 + h, 41), indexing="ij")
        q, _ = vect(A_, B_); j = np.argmin(q)
        if q[j] < best[0]:
            best = (q[j], (A_.ravel()[j], B_.ravel()[j]))
        (u0, v0), h = best[1], h / 4
    d, vol, a = deficits(*best[1])
    print(f"   raffiné : {best[0] * DEG:.4f}° en u = f(8)/f(4) = {best[1][0]:.5f}, v = f(6)/f(4) = {best[1][1]:.5f} ; volume {vol:.4f}")
    print("   déficits :", ecrit(d))
    # angle limite : quand le tétraèdre s'aplatit, chaque angle dièdre tend vers 0 ou π
    # (d) les trois familles
    print("\n(d) Familles du master, t = 4, 6, 8 ; u = f(8)/f(4), v = f(6)/f(4)")
    fam = {"1/(1+κt)": lambda k, t: 1 / (1 + k * t), "exp(−κt)": lambda k, t: math.exp(-k * t),
           "(1+t)^(−κ)": lambda k, t: (1 + t) ** (-k)}
    for nom, f in fam.items():
        def g(k):
            u, v = f(k, 8) / f(k, 4), f(k, 6) / f(k, 4)
            r = deficits(u, v)
            return None if r is None else (somme(u, v, r[0]), r[0], u, v)
        ks = np.arange(0, 3.0001, 0.0005); prev = None; racine = None; kmax = 0
        for k in ks:
            r = g(k)
            if r is None:
                break
            kmax = k
            if prev is not None and racine is None and np.sign(r[0]) != np.sign(prev[1][0]):
                lo, hi = prev[0], k
                for _ in range(60):
                    mid = (lo + hi) / 2
                    if np.sign(g(mid)[0]) == np.sign(g(lo)[0]):
                        lo = mid
                    else:
                        hi = mid
                racine = (lo + hi) / 2
            prev = (k, r)
        s, dd, u, v = g(racine)
        print(f"   {nom} : existe jusqu'à κ ≈ {kmax:.4f} ; changement de signe à κ = {racine:.5f} (u = {u:.4f}, v = {v:.4f})")
        print(f"      déficits : {ecrit(dd)} ; le plus grand {pire(dd) * DEG:.2f}°")
    # (e) trame entière, battement 12, longueurs de la loi au point optimal
    print("\n(e) Trame entière, battement 12, longueurs f(soutien) au point raffiné")
    u, v = best[1]
    C, d = data[12]
    P, V, E, edges, interior, *_ = b.topo(C)
    sout = np.bincount(E.ravel(), minlength=len(edges))
    f = {4: 1.0, 6: v, 8: u}
    Lfil = np.array([f.get(int(s), np.nan) for s in sout])
    # fils de bord : soutien autre que 4, 6, 8 ; on ne garde que les cellules aux six fils intérieurs
    ok = interior[E].all(1)
    ang, vol = b.dihedral_cm(Lfil[E[ok]])
    # les angles des cellules qui touchent le bord manquent : on ne juge que les fils dont toutes les cellules sont gardées
    tot = np.bincount(E[ok].ravel(), weights=ang.ravel(), minlength=len(edges))
    nb = np.bincount(E[ok].ravel(), minlength=len(edges))
    plein = interior & (nb == sout) & (nb > 0)
    eps = 2 * math.pi - tot
    dref, _, _ = deficits(u, v)
    ecart = 0
    for s in (4, 6, 8):
        m = plein & (sout == s)
        print(f"   soutien {s} : {m.sum()} fils ; déficits {eps[m].min() * DEG:+.4f}° à {eps[m].max() * DEG:+.4f}°")
    for key, s in (("soutien 8", 8), ("soutien 6", 6)):
        ecart = max(ecart, abs(eps[plein & (sout == s)] - dref[key]).max())
    m4 = plein & (sout == 4)
    ecart = max(ecart, np.minimum(abs(eps[m4] - dref["soutien 4, grille"]), abs(eps[m4] - dref["soutien 4, diagonale"])).max())
    print(f"   plus grand écart à la cellule type : {ecart:.1e} radian")
    print(f"   fils intérieurs de soutien autre que 4, 6, 8 : {(interior & ~np.isin(sout, [4, 6, 8])).sum()}")
    # Kuhn : angles dièdres du tétraèdre de Kuhn, pour la question 2
    Lk = np.array([[1, math.sqrt(2), math.sqrt(3), 1, math.sqrt(2), 1]])
    ak, _ = b.dihedral_cm(Lk)
    print("\nTétraèdre de Kuhn (x0x1, x0x2, x0x3, x1x2, x1x3, x2x3) : angles", np.round(ak[0] * DEG, 6))


main()
