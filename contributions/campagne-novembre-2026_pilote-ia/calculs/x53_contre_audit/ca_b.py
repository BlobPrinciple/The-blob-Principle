#!/usr/bin/env python3
"""X-53, contre-audit indépendant, partie B : courbure de Regge sur la trame de Maubach, sans le code du pilote.
Angles dièdres par les cofacteurs de la matrice de Cayley–Menger (cosinus : cos = C_kl / racine(C_kk C_ll), cofacteurs de la matrice bordée ; signe contrôlé contre un plongement) et la formule sin = 3 V L / (2 A A') (sinus),
sans plongement. Usage : python3 -I ca_b.py [battement max, défaut 15] > ca_b.out"""
import sys, math, itertools
import numpy as np

S = 1024                      # échelle entière
A = 2.0
ROOT = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [1, 1, 1]]) * S
BARY = ROOT.mean(0)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
TMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 15


def build(tmax):
    """Rend {t: (cellules en coordonnées entières, d)} pour t = 9..tmax."""
    C = ROOT[None, :, :].copy(); d = np.array([3])
    out = {}
    for t in range(1, tmax + 1):
        new = []; nd = []
        for dd in (1, 2, 3):
            m = d == dd
            if not m.any(): continue
            X = C[m]; z = (X[:, 0] + X[:, dd]) // 2
            assert ((X[:, 0] + X[:, dd]) % 2 == 0).all()
            c1 = X.copy(); c1[:, dd] = z
            c2 = np.concatenate([X[:, 1:dd + 1], z[:, None], X[:, dd + 1:]], axis=1)
            new += [c1, c2]; nd += [np.full(len(X), dd - 1 if dd > 1 else 3)] * 2
        C = np.concatenate(new); d = np.concatenate(nd)
        if t >= 9: out[t] = (C, d)
    return out


def topo(C):
    pts, idx = np.unique(C.reshape(-1, 3), axis=0, return_inverse=True)
    V = idx.reshape(-1, 4)
    n = len(pts)
    a = np.stack([V[:, i] for i, j in PAIRS], 1); b = np.stack([V[:, j] for i, j in PAIRS], 1)
    ek = np.minimum(a, b) * n + np.maximum(a, b)
    edges, E = np.unique(ek.ravel(), return_inverse=True); E = E.reshape(-1, 6)
    Vs = np.sort(V, 1)
    fk = np.stack([Vs[:, [0, 1, 2]], Vs[:, [0, 1, 3]], Vs[:, [0, 2, 3]], Vs[:, [1, 2, 3]]], 1).reshape(-1, 3)
    fcode = (fk[:, 0] * n + fk[:, 1]) * n + fk[:, 2]
    fu, fcnt = np.unique(fcode, return_counts=True)
    bfaces = fu[fcnt == 1]
    f0, f1, f2 = bfaces // (n * n), (bfaces // n) % n, bfaces % n
    be = np.unique(np.concatenate([np.minimum(x, y) * n + np.maximum(x, y) for x, y in ((f0, f1), (f0, f2), (f1, f2))]))
    interior = ~np.isin(edges, be)
    # contrôle de variété : faces portées par 1 ou 2 cellules ; Euler du complexe
    euler = n - len(edges) + len(fu) - len(V)
    deg = np.bincount(np.concatenate([edges // n, edges % n]), minlength=n).max()
    return pts, V, E, edges, interior, int(fcnt.max()), euler, int(deg), n


def dist(P, Q, geo):
    x, y = (P - BARY) / S, (Q - BARY) / S
    if geo == "plate":
        return np.sqrt(((x - y) ** 2).sum(-1))
    p = (x * y).sum(-1); nx = (x * x).sum(-1); ny = (y * y).sum(-1)
    if geo == "sphère":
        return A * np.arccos(np.clip((p + A * A) / np.sqrt((nx + A * A) * (ny + A * A)), -1, 1))
    if geo == "hyperbolique":
        return A * np.arccosh(np.maximum((A * A - p) / np.sqrt((A * A - nx) * (A * A - ny)), 1))
    if geo == "sphère×droite":
        p2 = x[..., 0] * y[..., 0] + x[..., 1] * y[..., 1]
        n2x = x[..., 0] ** 2 + x[..., 1] ** 2; n2y = y[..., 0] ** 2 + y[..., 1] ** 2
        ds = A * np.arccos(np.clip((p2 + A * A) / np.sqrt((n2x + A * A) * (n2y + A * A)), -1, 1))
        return np.sqrt(ds ** 2 + (x[..., 2] - y[..., 2]) ** 2)


def dihedral_cm(L):
    """L : (n, 6) longueurs dans l'ordre PAIRS. Rend angles (n, 6) et volumes, par Cayley–Menger."""
    n = len(L)
    D = np.zeros((n, 4, 4))
    for k, (i, j) in enumerate(PAIRS):
        D[:, i, j] = D[:, j, i] = L[:, k] ** 2
    CM = np.ones((n, 5, 5)); CM[:, 0, 0] = 0; CM[:, 1:, 1:] = D
    det = np.linalg.det(CM)
    vol = np.sqrt(np.maximum(det / 288.0, 0))
    inv = np.linalg.inv(CM)                     # cofacteur = det × inverse transposée (symétrique)
    cof = inv * det[:, None, None]
    def area(a, b, c):
        x, y, z = (np.sqrt(D[:, a, b]), np.sqrt(D[:, a, c]), np.sqrt(D[:, b, c]))
        s = (x + y + z) / 2
        return np.sqrt(np.maximum(s * (s - x) * (s - y) * (s - z), 0))
    ang = np.zeros((n, 6))
    for k, (i, j) in enumerate(PAIRS):
        kk, ll = [m for m in range(4) if m not in (i, j)]
        c = cof[:, kk + 1, ll + 1] / np.sqrt(cof[:, kk + 1, kk + 1] * cof[:, ll + 1, ll + 1])
        Ak = area(*[m for m in range(4) if m != kk]); Al = area(*[m for m in range(4) if m != ll])
        s = 3 * vol * L[:, k] / (2 * Ak * Al)
        ang[:, k] = np.arctan2(s, c)
    return ang, vol


def check_dihedral():
    rng = np.random.default_rng(0); P = rng.normal(size=(200, 4, 3))
    L = np.stack([np.linalg.norm(P[:, i] - P[:, j], axis=1) for i, j in PAIRS], 1)
    ang, vol = dihedral_cm(L); err = 0
    for k, (i, j) in enumerate(PAIRS):
        kk, ll = [m for m in range(4) if m not in (i, j)]
        e = P[:, j] - P[:, i]; e /= np.linalg.norm(e, axis=1)[:, None]
        u = P[:, kk] - P[:, i]; v = P[:, ll] - P[:, i]
        u -= (u * e).sum(1)[:, None] * e; v -= (v * e).sum(1)[:, None] * e
        ref = np.arccos(np.clip((u * v).sum(1) / np.linalg.norm(u, axis=1) / np.linalg.norm(v, axis=1), -1, 1))
        err = max(err, abs(ang[:, k] - ref).max())
    return err


def regge(P, V, E, edges, interior, geo):
    n = len(P)
    L = dist(P[edges // n], P[edges % n], geo)
    Lc = L[E]
    ang, vol = dihedral_cm(Lc)
    tot = np.bincount(E.ravel(), weights=ang.ravel(), minlength=len(edges))
    eps = np.where(interior, 2 * math.pi - tot, 0.0)
    part = (Lc * eps[E] * ang / tot[E]).sum(1)
    return eps, part, vol


TARGET = {"plate": 0.0, "sphère": 3 / A ** 2, "hyperbolique": -3 / A ** 2, "sphère×droite": 1 / A ** 2}
CUBES = [(5, 3, 1), (6, 3, 1), (6, 4, 1), (6, 4, 2)]


def main():
    print(f"python3 -I ca_b.py {TMAX}  (battements 9 à {TMAX} ; sphère × droite jusqu'au battement 15)")
    print(f"contrôle des angles dièdres (Cayley–Menger contre plongement, 200 tétraèdres) : écart max {check_dihedral():.1e}")
    data = build(TMAX)
    print("battement cellules sommets degré faces≤2 Euler formes  plat:|ε|max  sphère   hyperbolique  sphère×droite  cubes égaux (sph)")
    for t in sorted(data):
        C, d = data[t]
        P, V, E, edges, interior, fmax, euler, deg, n = topo(C)
        # formes : carrés des longueurs triés, normalisés
        sq = np.sort(np.stack([((C[:, i] - C[:, j]) ** 2).sum(1) for i, j in PAIRS], 1), 1)
        forms = len(np.unique(np.round(sq / sq[:, :1], 9), axis=0))
        bc = C.sum(1) / 4 / S                     # barycentres
        incube = [np.all((bc >= np.array(c) / 8) & (bc < (np.array(c) + 1) / 8), axis=1) for c in CUBES]
        U = np.any(incube, axis=0)
        res = {}
        for geo in ("plate", "sphère", "hyperbolique", "sphère×droite"):
            if t > 15 and geo == "sphère×droite":
                continue
            eps, part, vol = regge(P, V, E, edges, interior, geo)
            if geo == "plate":
                res[geo] = abs(eps[interior]).max()
            else:
                res[geo] = part[U].sum() / vol[U].sum() / TARGET[geo]
                if geo == "sphère":
                    cubes = [part[m].sum() / vol[m].sum() / TARGET[geo] for m in incube]
                    res["cubes"] = max(cubes) - min(cubes)
                # (f) loi du rang et (d) régions de côté 1/16
                if t in (12, 15, 18) and geo in ("sphère", "hyperbolique"):
                  for m in (16, 32, 64):
                    if 2 ** (t // 3) < m: continue
                    cote = S // m
                    c = (C.sum(1) // 4) // cote
                    bon = (c[:, 2] >= 1) & (c[:, 1] - c[:, 2] >= 2) & (c[:, 0] - c[:, 1] >= 2) & (c[:, 0] <= m - 2)
                    code = c[:, 0] + m * (c[:, 1] + m * c[:, 2])
                    u, inv, cnt = np.unique(code[bon], return_inverse=True, return_counts=True)
                    r = np.bincount(inv, weights=part[bon]) / np.bincount(inv, weights=vol[bon]) / TARGET[geo]
                    ctr = (np.stack([u % m, (u // m) % m, u // (m * m)], 1) + 0.5) / m - BARY / S
                    far = np.argmax((ctr ** 2).sum(1))
                    res.setdefault(f"reg_{geo}", []).append((m, len(u), int(cnt[0]), r.min(), r.mean(), r.max(), float(np.sqrt((ctr[far] ** 2).sum())), r[far]))
        print(f"{t:9d} {len(C):8d} {n:7d} {deg:5d} {fmax <= 2!s:>7} {euler:5d} {forms:6d}  {res['plate']:.1e}   {res['sphère']:.6f}  {res['hyperbolique']:.6f}"
              f"     {res.get('sphère×droite', float('nan')):.6f}     {res['cubes']:.1e}  U={U.sum()}")
        for geo in ("sphère", "hyperbolique"):
            for (m, nr, nc, a, b, cc, dfar, rfar) in res.get(f"reg_{geo}", []):
                print(f"      régions de côté 1/{m}, {geo} : {nr} régions de {nc} cellules ; plus petit {a:.6f} moyen {b:.6f} plus grand {cc:.6f} ; la plus éloignée ({dfar:.3f}) : {rfar:.6f}")
        if t % 3 == 0:
            # (f) carré de la longueur xi–xj = (j − i) × maille², dans l'ordre de la règle
            h2 = (S / 2 ** (t // 3)) ** 2
            ok = all(np.allclose(((C[:, i] - C[:, j]) ** 2).sum(1), (j - i) * h2) for i, j in PAIRS)
            print(f"      loi du rang (carré de xi–xj = (j − i) × maille²) : {ok}")
            # (c) miroirs x = 3/4, y = 1/2, z = 1/4 : conservent-ils la trame près de U ?
            key = lambda X: {tuple(sorted(map(tuple, c))) for c in X}
            for ax, (a, b) in zip(range(3), ((0, 1), (1, 2), (2, 3))):
                R = C[incube[a]].copy(); R[:, :, ax] = 2 * BARY[ax] - R[:, :, ax]
                print(f"      miroir du plan {'xyz'[ax]} = {BARY[ax] / S} : cellules du cube {a + 1} envoyées sur celles du cube {b + 1} : {key(R) == key(C[incube[b]])}")
            Rv = C[U].copy(); Rv = np.stack([S - Rv[:, :, 2], S - Rv[:, :, 1], S - Rv[:, :, 0]], axis=2)
            print(f"      symétrie (x, y, z) -> (1 - z, 1 - y, 1 - x) du tétraèdre de départ : U envoyée sur U : {key(Rv) == key(C[U])}")
            # le même miroir conserve-t-il la trame entière (cellules dont l'image reste dans le tétraèdre) ?
            R = C.copy(); R[:, :, 0] = 2 * BARY[0] - R[:, :, 0]
            inside = np.all((R[:, :, 0] <= S) & (R[:, :, 0] >= R[:, :, 1]), axis=1)
            print(f"      miroir x = 3/4 sur toute la trame (images restées dans le tétraèdre) : conservée : {key(R[inside]) <= key(C)}")


if __name__ == "__main__":
    main()
