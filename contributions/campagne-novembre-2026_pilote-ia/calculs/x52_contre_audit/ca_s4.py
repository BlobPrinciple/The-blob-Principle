#!/usr/bin/env python3
"""X-52, contre-audit indépendant : le S4 des permutations signées 3x3 (déterminant +1) devant JUNO.
Écrit sans lire le programme du pilote. Usage : python3 -I ca_s4.py > ca_s4.out"""
import itertools, math
import numpy as np
from fractions import Fraction

# ---------- 1. le groupe
G = []
for p in itertools.permutations(range(3)):
    for s in itertools.product((1, -1), repeat=3):
        M = np.zeros((3, 3), int)
        for i in range(3):
            M[i, p[i]] = s[i]
        if round(np.linalg.det(M)) == 1:
            G.append(M)
assert len(G) == 24
key = lambda M: tuple(M.ravel())
I = np.eye(3, dtype=int)
def ordre(M):
    A = M.copy(); k = 1
    while not (A == I).all():
        A = A @ M; k += 1
    return k
from collections import Counter
print("1. ordres :", dict(sorted(Counter(ordre(M) for M in G).items())))

# ---------- 2. sous-groupes abéliens
def engendre(gens):
    S = {key(I): I}
    front = list(S.values())
    while front:
        nf = []
        for A in front:
            for g in gens:
                B = A @ g
                if key(B) not in S:
                    S[key(B)] = B; nf.append(B)
        front = nf
    return S
sg = {}
for a in G:
    for b in G:
        if (a @ b == b @ a).all():
            S = engendre([a, b])
            sg[frozenset(S)] = S
ab = [S for S in sg.values()]
def droites(S):
    """vecteurs propres communs : diagonaliser une combinaison générique ; renvoie la base si 3 droites, sinon None"""
    rng = np.random.default_rng(1)
    M = sum(complex(*rng.normal(size=2)) * A for A in S.values())
    w, V = np.linalg.eig(M)
    if min(abs(w[i] - w[j]) for i in range(3) for j in range(i + 1, 3)) < 1e-8:
        return None
    for A in S.values():                     # contrôle : ce sont des vecteurs propres de chaque élément
        for k in range(3):
            v = V[:, k]; Av = A @ v
            lam = (v.conj() @ Av) / (v.conj() @ v)
            assert np.allclose(Av, lam * v)
    return V / np.linalg.norm(V, axis=0)
def nom(S):
    n = len(S); os_ = Counter(ordre(A) for A in S.values())
    if n == 4 and os_.get(4): return "Z4"
    if n == 4: return "Z2xZ2"
    return {1: "1", 2: "Z2", 3: "Z3"}.get(n, f"ordre{n}")
trois = [(nom(S), S, droites(S)) for S in ab if len(S) > 1]
trois3 = [t for t in trois if t[2] is not None]
print("2. sous-groupes abéliens non triviaux :", dict(Counter(t[0] for t in trois)))
print("   dont à trois droites propres communes :", dict(Counter(t[0] for t in trois3)))
z2 = [t for t in trois if t[0] == "Z2"]
# types de Z2 : diagonal (axe de face) ou non (axe d'arête)
print("   Z2 :", Counter("diagonal" if (np.diag(np.diag(list(S.values())[0] if not (list(S.values())[0] == I).all() else list(S.values())[1])) == (list(S.values())[0] if not (list(S.values())[0] == I).all() else list(S.values())[1])).all() else "hors diagonale" for _, S, _ in z2))

# ---------- 3. classes |U|^2
def ratio(x):
    """valeur arrondie ; affichée en fraction si elle en est une à 1e-12 près, sinon en décimal"""
    f = Fraction(x).limit_denominator(48)
    return f if abs(float(f) - x) < 1e-12 else round(float(x), 6)
def canon(P):
    """forme canonique à permutation près des lignes et des colonnes"""
    best = None
    for pr in itertools.permutations(range(P.shape[0])):
        for pc in itertools.permutations(range(P.shape[1])):
            t = tuple(tuple(P[i, j] for j in pc) for i in pr)
            if best is None or t < best: best = t
    return best
classes = Counter()
for (ne, Se, Ve) in trois3:
    for (nn, Sn, Vn) in trois3:
        U = Ve.conj().T @ Vn
        P = np.vectorize(ratio)(np.abs(U) ** 2)
        assert all(abs(float(P[i, j]) - abs(U[i, j]) ** 2) < 1e-6 for i in range(3) for j in range(3))
        classes[canon(P)] += 1
print(f"3. couples (G_e, G_nu) à trois droites : {sum(classes.values())} ; classes de |U|^2 : {len(classes)}")
for c, n in sorted(classes.items()):
    irr = any(not isinstance(x, Fraction) for r in c for x in r)
    print("   ", [[str(x) for x in r] for r in c], "couples :", n, "(entrées irrationnelles : 2 ± racine 3 sur 6, etc.)" if irr else "")

# ---------- 4. G_nu = Z2 : colonne |V_e^dagger v|^2
cols = Counter()
for (ne, Se, Ve) in trois3:
    for (_, Sn, _) in z2:
        g = [A for A in Sn.values() if not (A == I).all()][0]
        w, V = np.linalg.eig(g.astype(float))
        v = V[:, np.argmin(abs(w - 1))].real; v /= np.linalg.norm(v)
        c = np.vectorize(ratio)(np.abs(Ve.conj().T @ v) ** 2)
        cols[tuple(sorted(c, reverse=True))] += 1
print("4. colonnes pour G_nu = Z2 :", {tuple(str(x) for x in k): n for k, n in sorted(cols.items())})

# ---------- 5. écarts à la ligne de l'électron
s12, ds12 = 0.3036, 0.0064
S2, dS2 = 0.0851, 0.0024
s13 = (1 - math.sqrt(1 - S2)) / 2
ds13 = dS2 / (4 * math.sqrt(1 - S2))
c13 = 1 - s13
ligne = np.array([(1 - s12) * c13, s12 * c13, s13])
J = np.array([[-c13, -(1 - s12)], [c13, -s12], [0, 1]])   # dérivées par rapport à (s12, s13)
cov = J @ np.diag([ds12 ** 2, ds13 ** 2]) @ J.T
err = np.sqrt(np.diag(cov))
print(f"5. s13^2 = {s13:.5f} ± {ds13:.5f} ; ligne e = {ligne.round(5)} ± {err.round(5)}")
res = []
for c in classes:
    P = np.array([[float(x) for x in r] for r in c])
    best = None
    for i in range(3):
        for pc in itertools.permutations(range(3)):
            r = P[i, list(pc)]
            z = abs(r - ligne) / err
            d = r - ligne
            chi = float(d @ np.linalg.pinv(cov) @ d)
            cand = (z.max(), chi, [str(c[i][j]) for j in pc], z.round(2).tolist())
            if best is None or cand[0] < best[0]: best = cand
    res.append(best)
for zmax, chi, r, zz in sorted(res):
    print(f"   motif complet : meilleure ligne {r} ; écarts {zz} ; plus grand {zmax:.2f} sigma ; chi2 avec corrélations (2 ddl) {chi:.2f}")
print("   colonnes (Z2) : écart de chaque entrée placée dans chaque colonne de la ligne e")
for k in cols:
    for x in sorted(set(k), reverse=True):
        print(f"     entrée {x} : " + " ; ".join(f"colonne {j+1} {abs(float(x) - ligne[j]) / err[j]:.2f}" for j in range(3)))

# ---------- 6. TM1 : (2/3,1/6,1/6) en première colonne
s12_tm1 = 1 - 2 / (3 * c13)
print(f"6. TM1 : sin2 t12 imposé = 1 - 2/(3 c13^2) = {s12_tm1:.5f} ; écart à JUNO ({s12} ± {ds12}) : {(s12_tm1 - s12) / ds12:.2f} sigma"
      f" (incertitude de s13^2 propagée : {math.hypot(ds12, 2 / 3 * ds13 / c13**2):.5f} -> {(s12_tm1 - s12) / math.hypot(ds12, 2/3*ds13/c13**2):.2f})")
def cosd(t23deg, sx=s12_tm1):
    s23 = math.sin(math.radians(t23deg)); c23 = math.cos(math.radians(t23deg))
    a, b = math.sqrt(sx), math.sqrt(1 - sx); t = math.sqrt(s13)
    # |U_mu1|^2 = s12^2 c23^2 + c12^2 s13^2 s23^2 + 2 s12 c12 s13 s23 c23 cos d
    return (1 / 6 - sx * c23**2 - (1 - sx) * s13 * s23**2) / (2 * a * b * t * s23 * c23)
t23b = math.degrees(math.asin(math.sqrt(0.470)))
for t in (t23b, 41.27, 45.0, 49.86):
    c = cosd(t)
    print(f"   theta23 = {t:.2f} deg : cos delta = {c:+.4f}" + (f" ; delta = ±{math.degrees(math.acos(c)):.1f} deg" if abs(c) <= 1 else " ; hors de [-1, 1]"))
ts = np.linspace(41.27, 49.86, 2001); cs = [cosd(t) for t in ts]
ok = [(t, math.degrees(math.acos(c))) for t, c in zip(ts, cs) if abs(c) <= 1]
print(f"   sur l'intervalle à 3 sigma de theta23 : |delta| de {min(d for _, d in ok):.1f} à {max(d for _, d in ok):.1f} deg (soit delta de {360-max(d for _,d in ok):.1f} à {360-min(d for _,d in ok):.1f} ou de {min(d for _,d in ok):.1f} à {max(d for _,d in ok):.1f})")

# ---------- 7. précision future
for rel in (0.005,):
    d = s12 * rel
    print(f"7. incertitude 0,5 % ({d:.5f}) : écart TM1 {(s12_tm1 - s12) / d:.1f} sigma ; incertitude donnant 5 sigma : {(s12_tm1 - s12) / 5:.5f} ({100 * (s12_tm1 - s12) / 5 / s12:.2f} %)")

# ---------- 8. rapport des masses
m21, dm21, m31, dm31 = 7.388e-5, 0.078e-5, 2.509e-3, 0.027e-3
r = m21 / m31; dr = r * math.hypot(dm21 / m21, dm31 / m31); x = 17 - 12 * math.sqrt(2)
print(f"8. Dm21/Dm31 = {r:.5f} ± {dr:.5f} ; 17 - 12 sqrt2 = {x:.5f} ; écart {(r - x) / dr:+.2f} sigma")
