#!/usr/bin/env python3
"""X-53, contre-audit indépendant, partie A. N'importe ni x52_s4_melange.py ni x53_s4_structure.py.
Usage : python3 -I ca_a.py > ca_a.out"""
import itertools, math
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np
from scipy.optimize import minimize

I3 = np.eye(3, dtype=int)
G = []
for p in itertools.permutations(range(3)):
    for s in itertools.product((1, -1), repeat=3):
        M = np.zeros((3, 3), int)
        for i in range(3):
            M[i, p[i]] = s[i]
        if round(np.linalg.det(M)) == 1:
            G.append(M)
K = lambda M: tuple(M.ravel())
def ordre(M):
    A, k = M.copy(), 1
    while not (A == I3).all():
        A, k = A @ M, k + 1
    return k
def engendre(gens):
    S = {K(I3): I3}; f = [I3]
    while f:
        n = []
        for A in f:
            for g in gens:
                B = A @ g
                if K(B) not in S:
                    S[K(B)] = B; n.append(B)
        f = n
    return S
# tétraèdres
Tp = [np.array(v) for v in itertools.product((1, -1), repeat=3) if np.prod(v) == 1]
def effet(M):
    img = {tuple(M @ v) for v in Tp}
    return "conserve" if img == {tuple(v) for v in Tp} else "échange"
def espece(M):
    o = ordre(M)
    if o == 1: return "identité"
    if o == 3: return "ordre 3"
    if o == 4: return "quart de tour"
    return "demi-tour autour d'un cycle" if (np.diag(np.diag(M)) == M).all() else "demi-tour échangeant deux cycles"
print("A1. 24 éléments ; ordres", dict(sorted(Counter(ordre(M) for M in G).items())))
for (e, f), n in sorted(Counter((espece(M), effet(M)) for M in G).items()):
    print(f"   {e:35s} {f:9s} {n}")
cons = [M for M in G if effet(M) == "conserve"]
print("   conservent :", len(cons), "; sous-groupe :", len(engendre(cons)) == len(cons),
      "; règle : conserve si et seulement si la permutation est paire :", all((effet(M) == "conserve") == (round(np.linalg.det(abs(M))) == 1) for M in G))
print("   tous les éléments sont des rotations (déterminant +1) : l'échange des tétraèdres se fait par des rotations")

# sous-groupes abéliens à trois droites
sg = {}
for a in G:
    for b in G:
        if (a @ b == b @ a).all():
            S = engendre([a, b]); sg[frozenset(S)] = S
rng = np.random.default_rng(3)
def base(S):
    M = sum(complex(*rng.normal(size=2)) * A for A in S.values())
    w, V = np.linalg.eig(M)
    if min(abs(w[i] - w[j]) for i in range(3) for j in range(i + 1, 3)) < 1e-8: return None
    return V / np.linalg.norm(V, axis=0)
def nom(S):
    n = len(S); o = Counter(ordre(A) for A in S.values())
    if n == 4: return "Z4" if o.get(4) else ("Klein distingué" if all((np.diag(np.diag(A)) == A).all() for A in S.values()) else "Klein")
    return {2: "Z2", 3: "Z3"}.get(n, str(n))
T3 = [(nom(S), S, base(S)) for S in sg.values() if len(S) > 1 and base(S) is not None]
Z2 = [[A for A in S.values() if not (A == I3).all()][0] for S in sg.values() if len(S) == 2]
print("sous-groupes à trois droites :", Counter(t[0] for t in T3), "; Z2 :", len(Z2))
fr = lambda x: Fraction(x).limit_denominator(48)
def effet_groupe(S):
    e = {effet(A) for A in S.values()}
    return "conserve" if e == {"conserve"} else "échange en partie"

# A2
print("\nA2. 99 couples (G_e à trois droites, G_ν = Z2)")
tab = Counter(); tri = defaultdict(Counter)
for (n, S, V) in T3:
    for g in Z2:
        w, W = np.linalg.eig(g.astype(float)); v = W[:, np.argmin(abs(w - 1))].real; v /= np.linalg.norm(v)
        col = tuple(sorted((fr(abs(x) ** 2) for x in V.conj().T @ v), reverse=True))
        o = len(engendre(list(S.values()) + [g]))
        k = (tuple(map(str, col)), n, o, effet_groupe(S), effet(g))
        tab[k] += 1
        tri[(effet_groupe(S) == "conserve", effet(g) == "échange", o == 24)][tuple(map(str, col))] += 1
print(f"   total {sum(tab.values())}")
for k, c in sorted(tab.items()):
    print(f"   colonne {str(k[0]):24s} G_e {k[1]:16s} couples {c:3d} ordre {k[2]:2d} G_e {k[3]:18s} G_ν {k[4]}")
print("   tri (G_e conserve, G_ν échange, groupe entier) :")
for k in sorted(tri, reverse=True):
    print("     ", k, dict(tri[k]))

# A3 lignes fixées
s13c = 0.0851; ds = 0.0024
box = [(0.3036 - 3 * 0.0064, 0.3036 + 3 * 0.0064), (s13c - 3 * ds, s13c + 3 * ds), (math.radians(41.27), math.radians(49.86)), (math.radians(125), math.radians(365))]
def U2(x):
    s12, S2, t23, d = x
    s13 = (1 - math.sqrt(1 - S2)) / 2
    c12, sn12, c13, sn13 = math.sqrt(1 - s12), math.sqrt(s12), math.sqrt(1 - s13), math.sqrt(s13)
    c23, s23 = math.cos(t23), math.sin(t23); e = complex(math.cos(d), math.sin(d))
    U = np.array([[c12 * c13, sn12 * c13, sn13 / e],
                  [-sn12 * c23 - c12 * s23 * sn13 * e, c12 * c23 - sn12 * s23 * sn13 * e, s23 * c13],
                  [sn12 * s23 - c12 * c23 * sn13 * e, -c12 * s23 - sn12 * c23 * sn13 * e, c23 * c13]])
    return abs(U) ** 2
classes = {"(1,0,0)": (1, 0, 0), "(2/3,1/6,1/6)": (2/3, 1/6, 1/6), "(1/2,1/2,0)": (.5, .5, 0), "(1/2,1/4,1/4)": (.5, .25, .25), "(1/3,1/3,1/3)": (1/3, 1/3, 1/3)}
lo = np.array([b[0] for b in box]); hi = np.array([b[1] for b in box])
grid = [np.linspace(a, b, n) for (a, b), n in zip(box, (9, 9, 13, 49))]
print("\nA3. lignes fixées : plus petit max|écart| sur la boîte à 3σ (grille 9×9×13×49 puis Nelder–Mead borné)")
best_all = (9, None)
for nm, L in classes.items():
    for r, rn in enumerate("eμτ"):
        best = (9, None, None)
        for p in set(itertools.permutations(L)):
            p = np.array(p)
            f = lambda x: 9.0 if ((x < lo) | (x > hi)).any() else float(abs(U2(x)[r] - p).max())
            pts = sorted(((f(np.array(x)), x) for x in itertools.product(*grid)), key=lambda t: t[0])[:4]
            for v, x0 in pts:
                res = minimize(f, np.array(x0), method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-11, maxiter=4000))
                if res.fun < best[0]: best = (res.fun, tuple(np.round(p, 4)), res.x)
        x = best[2]
        print(f"   {nm:15s} ligne {rn} : {best[0]:.4f} ordre {best[1]} à sin²θ12={x[0]:.4f} sin²2θ13={x[1]:.4f} θ23={math.degrees(x[2]):.2f} δ={math.degrees(x[3]):.1f}")
        if best[0] < best_all[0]: best_all = (best[0], nm, rn)
print("   plus petit :", best_all, "; sous 0,002 :", best_all[0] < 0.002)

# A4
print("\nA4. un seul élément fixé")
vals = defaultdict(list)
for a in Z2:
    for b in Z2:
        def vec(g):
            w, W = np.linalg.eig(g.astype(float)); v = W[:, np.argmin(abs(w - 1))].real; return v / np.linalg.norm(v)
        x = fr(abs(vec(a) @ vec(b)) ** 2)
        vals[x].append(len(engendre([a, b])))
for x in sorted(vals):
    print(f"   {str(x):4s} : {len(vals[x])} couples ; ordres {sorted(set(vals[x]))}")
mn = np.full((3, 3), 9.0); mx = np.full((3, 3), -9.0)
for x in itertools.product(*[np.linspace(a, b, n) for (a, b), n in zip(box, (7, 7, 25, 97))]):
    P = U2(x); mn = np.minimum(mn, P); mx = np.maximum(mx, P)
for i, rn in enumerate("eμτ"):
    for j in range(3):
        comp = [str(v) for v in sorted(vals) if mn[i, j] <= float(v) <= mx[i, j]]
        print(f"   ({rn},{j+1}) [{mn[i,j]:.4f} ; {mx[i,j]:.4f}] compatibles : {comp}")
