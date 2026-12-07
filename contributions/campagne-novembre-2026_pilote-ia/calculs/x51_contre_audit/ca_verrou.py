#!/usr/bin/env python3
"""X-51, contre-audit : le « verrou de progression » contrôlé avec mon moteur (ca_moteur.py), sur sept lois dont trois
adverses de mon choix, et l'identité entre la règle de C-136c et celle de Stevenson (2008, §2) pour un Kuhn de type 0.
C1 : toute cellule de niveau minimal : toutes les cellules qui contiennent son fil le désignent, au même niveau.
C2 : corollaire 4.6 complet : toute voisine par une face qui contient le fil de T est soit de même niveau et désigne
     ce fil, soit d'un niveau de moins ET l'une de ses deux filles désigne ce fil.
Formes : classes des six longueurs d'arête au carré, rangées et rapportées à la plus grande.
Usage : python3 -I ca_verrou.py [plafond de cellules, défaut 12000]"""
import sys, math, hashlib, importlib.util, pathlib
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('m', ICI / 'ca_moteur.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
sp2 = importlib.util.spec_from_file_location('v', ICI.parent / 'x50_contre_audit' / 'ca_capture.py'); v = importlib.util.module_from_spec(sp2); sp2.loader.exec_module(v)
CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 12000


def u01(T, e, graine=7):
    a, b = sorted(T.P[x] for x in e)
    return int.from_bytes(hashlib.blake2b(repr((a, b, graine)).encode(), digest_size=8).digest(), 'big') / 2.0 ** 64


def mil(T, e):
    a, b = (T.P[x] for x in e)
    return tuple((p + q) / 2 / m.E for p, q in zip(a, b))


def touche_bord(T, e):
    # un bout du fil sur le bord du tétraèdre de départ (une coordonnée barycentrique nulle)
    for x in e:
        p, q, r = T.P[x]
        if p == m.E or r == 0 or p == q or q == r:
            return True
    return False


LOIS = {
    'L1 soutien': lambda T, e, t: T.soutien(e),
    'L5 6 avec p = 0,5': lambda T, e, t: 6 if u01(T, e) < 0.5 else 0,
    'L6 uniforme 0 à 12': lambda T, e, t: int(u01(T, e) * 13),
    'L7 40 avec p = 0,1': lambda T, e, t: 40 if u01(T, e) < 0.1 else 0,
    'A1 bord libre, intérieur 15': lambda T, e, t: 0 if touche_bord(T, e) else 15,
    'A2 S = 3 × niveau': lambda T, e, t: 3 * T.C[next(iter(T.ar[e]))][2],
    'A3 piège local 60, ailleurs 0': lambda T, e, t: 60 if sum((c - o) ** 2 for c, o in zip(mil(T, e), (0.6, 0.4, 0.2))) < 0.01 else 0,
}


def controles(T):
    faces = defaultdict(list)
    for c, (vv, d, k) in T.C.items():
        for tri in combinations(vv, 3):
            faces[frozenset(tri)].append(c)
    kmin = min(k for _, _, k in T.C.values())
    n1 = x1 = n2 = x2 = x2faible = 0
    for c, cell in T.C.items():
        vv, d, k = cell; e = T.fil(cell)
        if k == kmin:
            n1 += 1
            if not all(T.C[y][2] == k and T.fil(T.C[y]) == e for y in T.ar[e]):
                x1 += 1
        for tri in combinations(vv, 3):
            if not e <= set(tri):
                continue
            for y in faces[frozenset(tri)]:
                if y == c:
                    continue
                n2 += 1
                w, dy, ky = T.C[y]
                if ky == k:
                    ok = T.fil(T.C[y]) == e
                elif ky == k - 1:
                    # filles virtuelles de y : leurs fils désignés, en coordonnées
                    z = tuple((p + q) // 2 for p, q in zip(T.P[w[0]], T.P[w[dy]]))
                    P = lambda i: T.P[i]
                    f1 = [P(i) for i in w[:dy]] + [z] + [P(i) for i in w[dy + 1:]]
                    f2 = [P(i) for i in w[1:dy + 1]] + [z] + [P(i) for i in w[dy + 1:]]
                    d2 = dy - 1 if dy > 1 else 3
                    ec = {T.P[i] for i in e}
                    ok = any({f[0], f[d2]} == ec for f in (f1, f2))
                    if not ok:
                        x2faible += 0
                else:
                    ok = False; x2faible += 1
                if not ok:
                    x2 += 1
    return n1, x1, n2, x2, x2faible


def formes(T):
    s = set()
    for vv, d, k in T.C.values():
        L = sorted(sum((a - b) ** 2 for a, b in zip(T.P[i], T.P[j])) for i, j in combinations(vv, 2))
        s.add(tuple(Fraction(x, L[-1]) for x in L))
    return s


class Vue:
    pass


def variete(T):
    o = Vue(); o.cells = {c: (vv, k) for c, (vv, d, k) in T.C.items()}
    return v.Trame.variete(o)


def kuhn_stevenson(lmax=9):
    """Règle de Stevenson (types γ) contre règle de C-136c, depuis le même Kuhn ; ensembles de simplexes par niveau."""
    S = 1 << 12
    K = [(0, 0, 0), (S, 0, 0), (S, S, 0), (S, S, S)]
    mid = lambda a, b: tuple((p + q) // 2 for p, q in zip(a, b))
    A = [(tuple(K), 3)]; B = [(tuple(K), 0)]
    res = []
    for l in range(1, lmax + 1):
        nA = []
        for x, d in A:
            z = mid(x[0], x[d]); d2 = d - 1 if d > 1 else 3
            nA += [(x[:d] + (z,) + x[d + 1:], d2), (x[1:d + 1] + (z,) + x[d + 1:], d2)]
        nB = []
        n = 3
        for x, g in B:
            z = mid(x[0], x[n]); mid1 = list(x[1:g + 1]); mid2 = list(x[g + 1:n])
            nB += [(tuple([x[0], z] + mid1 + mid2), (g + 1) % n), (tuple([x[n], z] + mid1 + mid2[::-1]), (g + 1) % n)]
        A, B = nA, nB
        sa = {frozenset(x) for x, _ in A}; sb = {frozenset(x) for x, _ in B}
        # fils désignés comparés aussi
        fa = {(frozenset(x), frozenset((x[0], x[d]))) for x, d in A}
        fb = {(frozenset(x), frozenset((x[0], x[n]))) for x, g in B}
        res.append((l, len(sa), sa == sb, fa == fb))
    return res


if __name__ == '__main__':
    choix = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    if choix:
        LOIS = {k: f for k, f in LOIS.items() if k.split()[0] in choix}
    for l, n, same, samefil in kuhn_stevenson():
        print(f"Kuhn, niveau {l} : {n} simplexes ; mêmes simplexes que Stevenson type 0 : {same} ; mêmes fils désignés : {samefil}")
    for nom, loi in LOIS.items():
        T = m.Trame(); t = 0; N1 = X1 = N2 = X2 = XF = 0; F = set(); deg = 0
        kmin, depuis, attente = 0, 0, 0
        while len(T.C) < CAP and t < 300:
            t += 1; T.battement(t, loi)
            n1, x1, n2, x2, xf = controles(T); N1 += n1; X1 += x1; N2 += n2; X2 += x2; XF += xf
            F |= formes(T); deg = max(deg, T.degre())
            k0 = min(k for _, _, k in T.C.values())
            if k0 > kmin:
                attente = max(attente, t - depuis); kmin, depuis = k0, t
        k0, k1 = T.niveaux()
        Smax = max((c[2] for c in T.cedes), default=0)
        print(f"{nom:32s}: {t:3d} battements, {len(T.C):6d} cellules, niveaux {k0} à {k1} ; C1 {N1} contrôles, {X1} exceptions ;"
              f" C2 {N2} contrôles, {X2} exceptions (écart de niveau ≥ 2 : {XF}) ; formes {len(F)} ; degré {deg} ;"
              f" plus longue attente du niveau minimal {attente} (plus grande solidité cédée {Smax}) ; variété {variete(T)}")
        sys.stdout.flush()
