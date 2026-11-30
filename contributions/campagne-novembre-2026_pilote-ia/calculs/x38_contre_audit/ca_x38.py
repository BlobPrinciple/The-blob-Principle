#!/usr/bin/env python3
"""Contre-audit de X-38. Code ecrit a neuf : il n'importe ni x38_chaine.py ni aucun outil du laboratoire.
Arithmetique exacte : entiers de Python et fractions. Aucun numpy.
Usage : python3 -I ca_x38.py <partie> [arguments]     (voir le bas du fichier)
Rang r : r + 2 coordonnees ; produit <a,b> = 2 somme(a_i b_i) - somme(a) somme(b) ;
retournement d'un membre f d'une tuile T : (2/(r-1)) * (somme des autres) - f ; hauteur = somme des coordonnees."""
import itertools, json, math, random, sys, time
from fractions import Fraction as Q

def out(**d): print(json.dumps(d, ensure_ascii=False), flush=True)

# ------------------------------------------------------------------ algebre de base
def pr(a, b):
    return 2 * sum(x * y for x, y in zip(a, b)) - sum(a) * sum(b)
def vsum(vs):
    return tuple(map(sum, zip(*vs)))
def unit(n, i):
    return tuple(1 if j == i else 0 for j in range(n))
def h(x): return sum(x)

def flip3(T, f):
    s = vsum(T); return tuple(a - 2 * b for a, b in zip(s, f))      # (somme des 4 autres) - f = somme(T) - 2f
def flipT(T, f):
    z = flip3(T, f); return (T - {f}) | {z}, z

E = [unit(5, i) for i in range(5)]
R = frozenset(E)

def nullspace(rows, n):
    M = [[Q(x) for x in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = 1 / M[r][c]; M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    free = [c for c in range(n) if c not in piv]; B = []
    for fc in free:
        v = [Q(0)] * n; v[fc] = Q(1)
        for i, c in enumerate(piv): v[c] = -M[i][fc]
        B.append(v)
    return B

def qsqrt(q):
    q = Q(q)
    if q < 0: return None
    a, b = math.isqrt(q.numerator), math.isqrt(q.denominator)
    return Q(a, b) if a * a == q.numerator and b * b == q.denominator else None

def sides(C, r):
    """Les vecteurs de carre 1 lies aux r+1 membres de C (tous lies), rang r. Exacts ; None si irrationnels."""
    n = r + 2; C = list(C)
    rows = [[2 * c[j] - sum(c) for j in range(n)] for c in C]
    N = nullspace(rows, n); assert len(N) == 1, len(N)
    y = N[0]; yy = pr(y, y); assert yy > 0
    v = [Q(s, r - 1) for s in vsum(C)]
    need = 1 - pr(v, v); t = qsqrt(need / yy)
    if t is None: return None
    res = []
    for sg in (1, -1):
        x = tuple(a + sg * t * b for a, b in zip(v, y))
        if not all(c.denominator == 1 for c in x): return None
        res.append(tuple(int(c) for c in x))
    for x in res: assert pr(x, x) == 1 and all(pr(x, c) == -1 for c in C)
    return res

def gate(T, x):
    """Tuile-porte de x par descente : retourner tout membre autre que x dont l'autre cote est plus bas (C1)."""
    T = frozenset(T)
    while True:
        cand = sorted(y for y in T if y != x and h(flip3(T, y)) < h(y))
        if not cand: return T
        T, _ = flipT(T, cand[0])

def dist_descent(T):
    T = frozenset(T); n = 0
    while T != R:
        cand = sorted(y for y in T if h(flip3(T, y)) < h(y))
        if not cand: return None
        T, _ = flipT(T, cand[0]); n += 1
    return n

def signature_exact(G):
    """Signature d'une matrice symetrique rationnelle par congruence (pivot de Lagrange)."""
    A = [[Q(x) for x in row] for row in G]; n = len(A); pos = neg = 0; idx = list(range(n))
    while idx:
        i = next((k for k in idx if A[k][k] != 0), None)
        if i is None:
            pair = next(((k, l) for k in idx for l in idx if k != l and A[k][l] != 0), None)
            if pair is None: break
            k, l = pair
            for m in range(n): A[k][m] += A[l][m]
            for m in range(n): A[m][k] += A[m][l]
            continue
        p = A[i][i]
        if p > 0: pos += 1
        else: neg += 1
        for k in idx:
            if k != i and A[k][i] != 0:
                f = A[k][i] / p
                for m in range(n): A[k][m] -= f * A[i][m]
                for m in range(n): A[m][k] -= f * A[m][i]
        idx.remove(i)
    return pos, neg, n - pos - neg

# ------------------------------------------------------------------ P1
def P1():
    V = [0]; Ed = set(); res = []
    for g in range(6):
        n = len(V); res.append((g, n, len(Ed), len(Ed) == n * (n - 1) // 2))
        nV = [2 * v for v in V] + [2 * v + 1 for v in V]
        nE = {(2 * v, 2 * v + 1) for v in V}
        for (u, v) in Ed:
            for a in (2 * u, 2 * u + 1):
                for b in (2 * v, 2 * v + 1): nE.add((min(a, b), max(a, b)))
        V, Ed = nV, nE
    sig = {k: signature_exact([[2 * (i == j) - 1 for j in range(k)] for i in range(k)]) for k in range(1, 9)}
    out(partie='P1', generations=res, signatures={k: list(v) for k, v in sig.items()})

# ------------------------------------------------------------------ P2
def P2():
    lines = []
    for r in range(2, 9):
        n = r + 2; B = [unit(n, i) for i in range(n)]; K = B[:4]
        rows = [[2 * c[j] - sum(c) for j in range(n)] for c in K]
        N = nullspace(rows, n); dim = len(N)
        v = [Q(s, 2) for s in vsum(K)]; assert all(pr(v, c) == -1 for c in K)
        need = 1 - pr(v, v)
        d = dict(rang=r, dim_orthogonal=dim, carre_requis=str(need))
        if dim >= 1:
            Gm = [[pr(a, b) for b in N] for a in N]; d['signature_orthogonal'] = list(signature_exact(Gm))
        if r == 3:
            y = N[0]; t = qsqrt(need / pr(y, y)); sols = [tuple(a + sg * t * b for a, b in zip(v, y)) for sg in (1, -1)]
            d['solutions'] = [[str(c) for c in x] for x in sols]
            d['solutions_sont_e0_et_son_retourne'] = sorted(map(str, sols)) == sorted(map(str, [tuple(Q(c) for c in B[4]), tuple(Q(c) for c in flip3(B, B[4]))]))
            # appariement maximal : 4 meres, 2 places, chacune permise a toutes
            d['appariement_maximal'] = 2
        if r == 2:
            places = []
            for i in range(4):
                tri = [B[j] for j in range(4) if j != i]; s = sides(tri, 2); assert B[i] in s
                places.append([x for x in s if x != B[i]][0])
            d['places'] = len(set(places))
            d['appariements_complets'] = sum(1 for p in itertools.permutations(range(4)) if all(B[k] in [B[j] for j in range(4) if j != p[k]] for k in range(4)))
        lines.append(d)
    out(partie='P2', rangs=lines)

# ------------------------------------------------------------------ 19/144 : choix dans l'ordre a la generation 4
def p19():
    # choisisseurs : a (=e0, hors de K), ma, u, v ; places M_j, j dans K = {ma, mb, u, v} ; x peut prendre M_j ssi x != j
    K = ['ma', 'mb', 'u', 'v']; chooser = ['a', 'ma', 'u', 'v']
    allowed = {c: [j for j in K if j != c] for c in chooser}
    total = Q(0); orders_with_block = 0; per_order = {}
    def rec(order, k, taken):
        if k == len(order): return Q(0)
        c = order[k]; opts = [j for j in allowed[c] if j not in taken]
        if not opts: return Q(1)
        return sum(rec(order, k + 1, taken | {j}) for j in opts) / len(opts)
    for order in itertools.permutations(chooser):
        p = rec(order, 0, frozenset()); per_order[''.join(o[0] if o != 'ma' else 'M' for o in order)] = str(p)
        total += p; orders_with_block += (p > 0)
    total /= 24
    # variante : on compte aussi mb parmi les choisisseurs des M_j (lecture alternative)
    out(partie='19/144', probabilite_de_blocage=str(total), valeur=float(total), ordres_ou_un_blocage_est_possible=orders_with_block, sur=24)

# ------------------------------------------------------------------ P3 (a) : regle de T28 adaptee, depuis un point, rang 3
def proper_daughters(T, c, born):
    res = []
    for m in sorted(T):
        if m == c: continue
        T2, z = flipT(T, m)
        if z in born: continue
        if gate(T2, z) == T2: res.append((z, m, T2))
    return res

def realise_T35(rng, G, gen4='appariement', strat='hasard', check_all=False):
    born = {}; order_list = []
    def birth(x, g, mother=None, T=None):
        assert x not in born
        for y in order_list:
            p = pr(x, y)
            if p > -1: raise AssertionError(('chevauchement', x, y, p))
        if mother is not None: assert pr(x, mother) == -1
        born[x] = g; order_list.append(x)
    p, q = E[1], E[2]
    birth(p, 0); birth(q, 1); birth(E[3], 2); birth(E[4], 2)
    N = [1, 2, 4]
    K = E[1:]
    a = E[0]; b = flip3(R, E[0])
    ma, mb = rng.sample(K, 2)
    tile = {e: R for e in E}; tile[b] = flipT(R, E[0])[0]
    last = {ma: a, mb: b}; mother = {a: ma, b: mb}
    birth(a, 3, ma); birth(b, 3, mb); N.append(len(born))
    stats = dict(plancher_hors_ou_mere_hors=0, naissances=0)
    blocked = None
    for g in range(4, G + 1):
        cand = {}
        for c in list(order_list):
            if c in last:
                l = last[c]; cand[c] = [t for t in proper_daughters(tile[l], l, born) if t[1] != c]
            else:
                cand[c] = proper_daughters(tile[c], c, born)
        choice = {}
        if g == 4 and gen4 == 'appariement':
            cs = list(cand); rng.shuffle(cs)
            def bt(k, used):
                if k == len(cs): return True
                c = cs[k]; opts = cand[c][:]; rng.shuffle(opts)
                for t in opts:
                    if t[0] not in used:
                        choice[c] = t
                        if bt(k + 1, used | {t[0]}): return True
                        del choice[c]
                return False
            if not bt(0, frozenset()): blocked = g; break
        else:
            cs = list(cand); rng.shuffle(cs)
            if strat == 'adverse':          # les nouvelles-nees choisissent d'abord, et prennent de preference ce que leur mere voudrait
                cs.sort(key=lambda c: 0 if c not in last else 1)
            taken = set()
            for c in cs:
                opts = [t for t in cand[c] if t[0] not in taken]
                if not opts: blocked = g; break
                if strat == 'adverse' and c in mother and mother[c] in cand:
                    want = {t[0] for t in cand[mother[c]]}
                    pref = [t for t in opts if t[0] in want]
                    t = (pref or opts)[0]
                else:
                    t = rng.choice(opts)
                choice[c] = t; taken.add(t[0])
            if blocked: break
        for c, (z, m, T2) in choice.items():
            F = T2 - {z}
            stats['naissances'] += 1
            if not (c in F and all(f in born and born[f] < g for f in F)): stats['plancher_hors_ou_mere_hors'] += 1
        for c, (z, m, T2) in choice.items():
            tile[z] = T2; last[c] = z; mother[z] = c
        for c, (z, m, T2) in choice.items(): birth(z, g, c)
        N.append(len(born))
    return N, blocked, stats, born, mother

def P3a(n, G, seed0, gen4='appariement', strat='hasard'):
    expect = [1, 2, 4, 6] + [3 * 2 ** (g - 2) for g in range(4, G + 1)]
    tot = dict(tirages=0, exacts=0, blocages=0, blocages_par_generation={}, plancher_hors_ou_mere_hors=0, naissances=0)
    t0 = time.time()
    for s in range(seed0, seed0 + n):
        rng = random.Random(s)
        Nn, bl, st, born, mother = realise_T35(rng, G, gen4, strat)
        tot['tirages'] += 1; tot['exacts'] += (Nn == expect and bl is None)
        if bl: tot['blocages'] += 1; tot['blocages_par_generation'][bl] = tot['blocages_par_generation'].get(bl, 0) + 1
        tot['plancher_hors_ou_mere_hors'] += st['plancher_hors_ou_mere_hors']; tot['naissances'] += st['naissances']
    out(partie='P3a', generation_4=gen4, strategie=strat, generations=G, attendu=expect, duree_s=round(time.time() - t0, 1), **tot)

# ------------------------------------------------------------------ tissu general (rang 2 ou 3), regle libre : appariement maximal
class Tissue:
    def __init__(self, r):
        self.r = r; self.L = []; self.idx = {}; self.gen = []; self.nb = []; self.cells = {}   # cellule (frozenset) -> (cote1, cote2)
        self.face = {}
    def birth(self, x, g):
        assert x not in self.idx
        nb = []
        for j, y in enumerate(self.L):
            p = pr(x, y)
            if p > -1: raise AssertionError(('chevauchement', x, y, p))
            if p == -1: nb.append(j)
        i = len(self.L); self.L.append(x); self.idx[x] = i; self.gen.append(g); self.nb.append(set(nb))
        for j in nb: self.nb[j].add(i)
        for grp in itertools.combinations(nb, self.r):
            if all(b in self.nb[a2] for a2, b in itertools.combinations(grp, 2)):
                C = frozenset([self.L[k] for k in grp] + [x]); s = sides(C, self.r)
                assert s is not None, 'cotes irrationnels'
                self.cells[C] = tuple(s)
        return nb
    def places(self):
        P = {}
        for C, ss in self.cells.items():
            for s in ss:
                if s not in self.idx: P.setdefault(s, set()).update(self.idx[c] for c in C)
        return P

def max_matching(mothers, adj, rng):
    mothers = list(mothers); rng.shuffle(mothers); match_p = {}; match_m = {}
    adjl = {m: sorted(adj[m]) for m in mothers}
    for m in mothers: rng.shuffle(adjl[m])
    sys.setrecursionlimit(1000000)
    def aug(m, seen):
        for z in adjl[m]:
            if z in seen: continue
            seen.add(z)
            if z not in match_p or aug(match_p[z], seen):
                match_p[z] = m; match_m[m] = z; return True
        return False
    for m in mothers: aug(m, set())
    return match_m

def P3b(n, G, seed0):
    expect = [1, 2, 4, 6] + [3 * 2 ** (g - 2) for g in range(4, G + 1)]
    tot = dict(tirages=0, exacts=0, appariements_incomplets_g4_et_plus=0, naissances_g4_et_plus=0, nees_avant_un_de_leurs_parents=0, nees_avant_leurs_quatre_parents=0, cellules_sans_cote_ne_hors_tetraedre=0)
    t0 = time.time()
    for s in range(seed0, seed0 + n):
        rng = random.Random(s); Ti = Tissue(3)
        Ti.birth(E[1], 0); Ti.birth(E[2], 1); Ti.birth(E[3], 2); Ti.birth(E[4], 2); N = [1, 2, 4]
        for g in range(3, G + 1):
            P = Ti.places(); adj = {m: set() for m in range(len(Ti.L))}
            for z, ms in P.items():
                for m in ms: adj[m].add(z)
            mm = max_matching(range(len(Ti.L)), adj, rng)
            if g >= 4 and len(mm) < len(Ti.L): tot['appariements_incomplets_g4_et_plus'] += 1
            news = list(mm.values())
            for z in news:
                if g >= 4:
                    tot['naissances_g4_et_plus'] += 1
                    C = next(C for C, ss in Ti.cells.items() if z in ss)
                    T = gate(C | {z}, z); F = T - {z}
                    early = [f for f in F if f in Ti.idx and Ti.gen[Ti.idx[f]] < g]
                    if len(early) < 4: tot['nees_avant_un_de_leurs_parents'] += 1
                    if len(early) == 0: tot['nees_avant_leurs_quatre_parents'] += 1
            for z in news: Ti.birth(z, g)
            N.append(len(Ti.L))
        tot['cellules_sans_cote_ne_hors_tetraedre'] += sum(1 for C, ss in Ti.cells.items() if not any(x in Ti.idx for x in ss))
        tot['tirages'] += 1; tot['exacts'] += (N == expect)
    out(partie='P3b', generations=G, duree_s=round(time.time() - t0, 1), **tot)

# ------------------------------------------------------------------ P4 : rang 2
def P4(n, G, seed0):
    B = [unit(4, i) for i in range(4)]
    tot = dict(tirages=0, exacts=0, appariements_incomplets=0, naissances_sans_exactement_trois_voisins_nes=0, paires_liees_hors_parente=0)
    t0 = time.time()
    for s in range(seed0, seed0 + n):
        rng = random.Random(s); Ti = Tissue(2); face = {}
        Ti.birth(B[0], 0); Ti.birth(B[1], 1); Ti.birth(B[2], 2); Ti.birth(B[3], 2); N = [1, 2, 4]
        for g in range(3, G + 1):
            P = Ti.places(); adj = {m: set() for m in range(len(Ti.L))}
            for z, ms in P.items():
                for m in ms: adj[m].add(z)
            mm = max_matching(range(len(Ti.L)), adj, rng)
            if len(mm) < len(Ti.L): tot['appariements_incomplets'] += 1
            start = len(Ti.L)
            for z in mm.values():
                nb = Ti.birth(z, g); face[z] = {Ti.L[j] for j in nb}
                if len(nb) != 3 or any(j >= start for j in nb): tot['naissances_sans_exactement_trois_voisins_nes'] += 1
            N.append(len(Ti.L))
        first = set(B)
        for i, x in enumerate(Ti.L):
            for j in Ti.nb[i]:
                if j <= i: continue
                y = Ti.L[j]
                if x in first and y in first: continue
                if x not in face.get(y, ()) and y not in face.get(x, ()): tot['paires_liees_hors_parente'] += 1
        tot['tirages'] += 1; tot['exacts'] += (N == [2 ** g for g in range(G + 1)])
    out(partie='P4', generations=G, duree_s=round(time.time() - t0, 1), **tot)

# ------------------------------------------------------------------ P5
def P5():
    res = []
    for r in range(3, 13):
        n = r + 2; B = [tuple(Q(c) for c in unit(n, i)) for i in range(n)]; tau = B[:r]; st = vsum(tau)
        x = [B[r], B[r + 1]]; k = Q(2, r - 1); first = None; back = None; prods = {}
        for m in range(2, 10):
            nx = tuple(k * (a + b) - c for a, b, c in zip(st, x[-1], x[-2]))
            assert pr(nx, nx) == 1 and all(pr(nx, t) == -1 for t in tau) and pr(nx, x[-1]) == -1
            x.append(nx); p = pr(x[0], nx); prods[m] = str(p)
            if first is None and p > -1: first = m
            if back is None and nx == x[0]: back = m
        res.append(dict(rang=r, premier_pas_produit_sup_moins_un=first, produit=prods.get(first), retour_au_depart=back, produits_pas_2_a_5=[prods[m] for m in range(2, 6)]))
    out(partie='P5', rangs=res)

# ------------------------------------------------------------------ paliers (regle a la lettre), P7, P8, P9, P10
def paliers(n):
    Ti = Tissue(3); sizes = [5]
    for e in E: Ti.birth(e, 0)
    for p in range(1, n + 1):
        P = Ti.places(); new = sorted(P)
        for z in new: Ti.birth(z, p)
        sizes.append(len(new))
    return Ti, sizes

def P7P9():
    t0 = time.time(); Ti, sizes = paliers(4); N = len(Ti.L); V = Ti.nb
    tri = [(a, b, c) for a in range(N) for b in V[a] if b > a for c in (V[a] & V[b]) if c > b]
    quad = [(a, b, c, d) for (a, b, c) in tri for d in (V[a] & V[b] & V[c]) if d > c]
    five = [q + (e,) for q in quad for e in (V[q[0]] & V[q[1]] & V[q[2]] & V[q[3]]) if e > q[3]]
    qok = 0
    for q in quad:
        C = [Ti.L[i] for i in q]; s = sides(C, 3)
        qok += (s is not None and dist_descent(frozenset(C) | {s[0]}) is not None)
    fok = sum(1 for f in five if dist_descent(frozenset(Ti.L[i] for i in f)) is not None)
    out(partie='P7', paliers=sizes, constituants=N, groupes_de_trois=len(tri), groupes_de_quatre=len(quad), cellules_de_A=qok, groupes_de_cinq=len(five), tuiles_de_A=fok)
    c = dict(groupes=0, fermeture_7=0, opposes_2s=0, ordre=0, distances=0, a_plus_petits_que_s=0, plus_proche_est_plus_basse=0)
    for (a, b, cc) in tri:
        tau = [Ti.L[a], Ti.L[b], Ti.L[cc]]; st = vsum(tau); s = h(st)
        w = Ti.L[min(V[a] & V[b] & V[cc])]; s1 = sides(tau + [w], 3); x = [w, s1[0]]
        for _ in range(7): x.append(tuple(p + q - r for p, q, r in zip(st, x[-1], x[-2])))
        c['groupes'] += 1; c['fermeture_7'] += (x[6] == x[0] and x[7] == x[1])
        al = [h(v) for v in x[:6]]; c['opposes_2s'] += all(al[k] + al[k + 3] == 2 * s for k in range(3))
        dist = [dist_descent(frozenset(tau) | {x[k], x[(k + 1) % 6]}) for k in range(6)]
        k0 = min(range(6), key=lambda k: dist[k]); rel = [dist[(k0 + j) % 6] - dist[k0] for j in range(6)]
        c['distances'] += (rel == [0, 1, 2, 3, 2, 1])
        r_ = [al[(k0 + j) % 6] for j in range(6)]
        c['ordre'] += (max(r_[0], r_[1]) < min(r_[2], r_[5]) and max(r_[2], r_[5]) < min(r_[3], r_[4]))
        c['a_plus_petits_que_s'] += (r_[0] < s and r_[1] < s)
        kb = min(range(6), key=lambda k: al[k] + al[(k + 1) % 6]); c['plus_proche_est_plus_basse'] += (kb == k0)
    out(partie='P9', duree_s=round(time.time() - t0, 1), **c)

def P8P10(n):
    t0 = time.time(); Ti, sizes = paliers(n); c = dict(hors_racine=0, paires=0, exceptions=0, mur_plancher=0, mur_oppose=0, plancher_pas_ne_avant=0); gaps = {}
    floor = {}
    for i, x in enumerate(Ti.L):
        if x in R: continue
        C = next(C for C, ss in Ti.cells.items() if x in ss and all(Ti.gen[Ti.idx[y]] < Ti.gen[i] for y in C))
        T = gate(C | {x}, x); F = T - {x}; floor[x] = F; a = flip3(T, x); c['hors_racine'] += 1
        c['plancher_pas_ne_avant'] += not all(f in Ti.idx and Ti.gen[Ti.idx[f]] < Ti.gen[i] for f in F)
        c['mur_plancher'] += not (h(x) > h(a))
        for f in F:
            c['paires'] += 1; e = h(x) - h(f); gaps[e] = gaps.get(e, 0) + 1
            c['exceptions'] += (e < 2); c['mur_oppose'] += not (h(flip3(T, f)) > h(f))
    out(partie='P8', paliers=sizes, constituants=len(Ti.L), plus_petits_ecarts=sorted(gaps.items())[:4], duree_s=round(time.time() - t0, 1), **c)
    N5 = sum(sizes[:6]); cous = []; linked = 0; par = 0
    for i in range(N5):
        for j in Ti.nb[i]:
            if j <= i or j >= N5: continue
            x, y = Ti.L[i], Ti.L[j]; linked += 1
            if x in R and y in R: continue
            if (y in floor and x in floor[y]) or (x in floor and y in floor[x]): par += 1
            else: cous.append((x, y))
    same = sum(1 for x, y in cous if h(x) == h(y)); dif = {}
    for x, y in cous: d = abs(h(x) - h(y)); dif[d] = dif.get(d, 0) + 1
    out(partie='P10', constituants_paliers_0_5=N5, paires_liees=linked, parent_enfant=par, cousins=len(cous), meme_hauteur=same, ecarts=sorted(dif.items()))

def P8m(n, seed):
    rng = random.Random(seed); c = dict(tuiles=0, constituants=0, paires=0, exceptions=0, chiffres_max=0)
    for _ in range(n):
        T = R
        for _ in range(rng.randint(1, 60)): T, _z = flipT(T, rng.choice(sorted(T)))
        c['tuiles'] += 1
        for x in T:
            if x in R: continue
            Tx = gate(T, x); a = flip3(Tx, x); c['constituants'] += 1
            for f in Tx - {x}:
                c['paires'] += 1; c['exceptions'] += not (h(x) >= h(f) + 2 and h(x) > h(a) and h(flip3(Tx, f)) > h(f))
            c['chiffres_max'] = max(c['chiffres_max'], len(str(h(x))))
    out(partie='P8m', **c)

# ------------------------------------------------------------------ P12, P13 : parcours en largeur, independant de (C1)
def bfs(D):
    start = tuple(E); dist = {R: 0}; front = [start]; pos = {e: i for i, e in enumerate(E)}; bad_pos = 0
    for k in range(1, D + 1):
        nf = []
        for T in front:
            s = vsum(T)
            for i in range(5):
                z = tuple(a - 2 * b for a, b in zip(s, T[i])); T2 = T[:i] + (z,) + T[i + 1:]
                if pos.setdefault(z, i) != i: bad_pos += 1
                F2 = frozenset(T2)
                if F2 not in dist: dist[F2] = k; nf.append(T2)
        front = nf
    return dist, pos, bad_pos

def P12P13(D):
    t0 = time.time(); dist, pos, bad = bfs(D)
    c = dict(tuiles=len(dist), par_distance=[sum(1 for v in dist.values() if v == k) for k in range(D + 1)], murs=0, desaccords=0, egalites=0, meme_distance=0, positions_incoherentes=bad)
    for T, d in dist.items():
        if d >= D: continue
        for f in T:
            T2, z = flipT(T, f); d2 = dist[T2]; c['murs'] += 1
            c['egalites'] += (h(z) == h(f)); c['meme_distance'] += (d2 == d); c['desaccords'] += ((d2 < d) != (h(z) < h(f)))
    best = {}
    for T, d in dist.items():
        for v in T:
            if v not in best or d < best[v][0]: best[v] = (d, [T])
            elif d == best[v][0]: best[v][1].append(T)
    cons = [v for v, (d, L) in best.items() if d <= D - 1]
    c['constituants_porte_a_distance_au_plus'] = (D - 1, len(cons))
    c['tuile_la_plus_proche_unique'] = sum(1 for v in cons if len(best[v][1]) == 1)
    c['egale_a_la_descente'] = sum(1 for v in cons if gate(best[v][1][0], v) == best[v][1][0])
    out(partie='P12', duree_s=round(time.time() - t0, 1), **c)
    # P13
    t0 = time.time(); cons.sort(); n = len(cons); mx = None; badform = 0; linked_same = 0; linked = 0
    S = [sum(v) for v in cons]; P = [pos[v] for v in cons]
    for i in range(n):
        a = cons[i]; sa = S[i]; pa = P[i]
        for j in range(i + 1, n):
            b = cons[j]
            p = 2 * (a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3] + a[4] * b[4]) - sa * S[j]
            if mx is None or p > mx: mx = p
            if pa != P[j]:
                if (-1 - p) % 6 != 0 or p > -1: badform += 1
            else:
                if (1 - p) % 6 != 0 or p > -5: badform += 1
            if p == -1:
                linked += 1; linked_same += (pa == P[j])
    out(partie='P13', constituants=n, paires=n * (n - 1) // 2, plus_grand_produit=mx, hors_forme=badform, paires_liees=linked, liees_meme_position=linked_same,
        par_position=[sum(1 for v in cons if pos[v] == k) for k in range(5)], duree_s=round(time.time() - t0, 1))

# ------------------------------------------------------------------ P6 : homogeneite
def ball(T0, d):
    seen = {T0: 0}; fr = [T0]
    for k in range(1, d + 1):
        nf = []
        for T in fr:
            for f in T:
                T2, _ = flipT(T, f)
                if T2 not in seen: seen[T2] = k; nf.append(T2)
        fr = nf
    return seen

def det_frac(M):
    M = [[Q(x) for x in r] for r in M]; n = len(M); d = Q(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Q(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f * M[i][c]
    return d

def P6(n, D, seed):
    t0 = time.time(); B0 = ball(R, D); rng = random.Random(seed); c = dict(tuiles=0, det_pm1=0, produit_conserve=0, boule_sur_boule=0, hauteurs_identiques=0, marche_max=0)
    h0 = sorted(h(v) for v in {v for T in B0 for v in T})
    for _ in range(n):
        T = R; st = rng.randint(1, 40)
        for _ in range(st): T, _z = flipT(T, rng.choice(sorted(T)))
        img = sorted(T); rng.shuffle(img)
        L = lambda x: tuple(sum(x[i] * img[i][k] for i in range(5)) for k in range(5))
        c['tuiles'] += 1; c['marche_max'] = max(c['marche_max'], st)
        c['det_pm1'] += det_frac(img) in (1, -1)
        c['produit_conserve'] += all(pr(img[i], img[j]) == (1 if i == j else -1) for i in range(5) for j in range(5))
        imB = {frozenset(L(v) for v in Tt) for Tt in B0}; BT = ball(frozenset(T), D)
        c['boule_sur_boule'] += (imB == set(BT))
        ST = vsum(T); hT = sorted(-pr(v, ST) // 3 for v in {v for Tt in BT for v in Tt}); c['hauteurs_identiques'] += (hT == h0)
    out(partie='P6', rayon=D, tuiles_dans_la_boule=len(B0), duree_s=round(time.time() - t0, 1), **c)

# ------------------------------------------------------------------ P11
def P11(D):
    t0 = time.time(); dist, pos, _ = bfs(D); best = {}
    for T, d in dist.items():
        for v in T:
            if v not in best or d < best[v]: best[v] = d
    lines = []
    for d in range(D + 1):
        hs = [h(v) for v, dd in best.items() if dd == d]
        sans_nouveau = sum(1 for T, dd in dist.items() if dd == d and all(best[v] < d for v in T)) if d > 0 else 0
        lines.append(dict(d=d, tuiles=sum(1 for v in dist.values() if v == d), nouveaux=len(hs), H=max(hs), m=min(hs), tuiles_sans_constituant_nouveau=sans_nouveau))
    out(partie='P11', niveaux=lines, duree_s=round(time.time() - t0, 1))

# ------------------------------------------------------------------ Lemme A en profondeur : coefficients positifs (independant de (C1))
def lemmeA(n, steps, seed):
    rng = random.Random(seed); c = dict(constituants=0, coefficients_negatifs_ou_non_entiers=0, hauteur_paire=0, chiffres_max=0)
    for _ in range(n):
        T = list(E)
        for _ in range(rng.randint(1, steps)):
            i = rng.randrange(5); s = vsum(T); T[i] = tuple(a - 2 * b for a, b in zip(s, T[i]))
        for j, x in enumerate(T):
            C = h(x) - 1
            if C % 2: c['hauteur_paire'] += 1; continue
            C //= 2; ok = True
            for k in range(5):
                num = (1 if k == j else 0) + C - x[k]
                if num % 3 or num < 0: ok = False
            c['constituants'] += 1; c['coefficients_negatifs_ou_non_entiers'] += (not ok); c['chiffres_max'] = max(c['chiffres_max'], len(str(h(x))))
    out(partie='lemmeA_profond', **c)

# ------------------------------------------------------------------ T41 : la succession des naissances vue d'autres tuiles
def observateurs(seed, G, ntiles, depth):
    rng = random.Random(seed)
    Nn, bl, st, born, mother = realise_T35(rng, G)
    pairs = [(mother[z], z) for z in mother if z not in R]   # (mere, fille) reelles de la realisation, fille hors de la racine
    assert all(h(z) > h(m) for m, z in pairs)                  # vu de R : la fille est plus haute (T38 + plancher)
    B = ball(R, depth); tiles = sorted(B, key=lambda T: (B[T], sorted(T))); tiles = [T for T in tiles if T != R][:ntiles]
    inv = 0; eq = 0; tested = 0; worst = None; tiles_with_inv = 0; first_dist = None
    for T in tiles:
        ST = vsum(T); hT = lambda v: -pr(v, ST) // 3; k = 0
        for m, z in pairs:
            tested += 1
            if hT(z) < hT(m):
                inv += 1; k += 1
                if worst is None:
                    first_dist = B[T]
                    worst = dict(distance_de_la_tuile_a_R=B[T], tuile=[list(v) for v in sorted(T)], mere=list(m), fille=list(z), h_R_mere=h(m), h_R_fille=h(z), h_T_mere=hT(m), h_T_fille=hT(z))
            elif hT(z) == hT(m): eq += 1
        tiles_with_inv += (k > 0)
    out(partie='T41_succession_par_observateur', generations=G, paires_mere_fille_hors_racine=len(pairs), tuiles_observateurs=len(tiles), comparaisons=tested,
        fille_strictement_plus_tot_que_sa_mere=inv, egalites=eq, tuiles_ou_l_ordre_s_inverse=tiles_with_inv, premier_exemple=worst)

# ------------------------------------------------------------------ compte par hauteur
def compte(Hmax):
    t0 = time.time(); seen = {R}; stack = [R]; cons = set(E)
    while stack:
        T = stack.pop()
        for f in T:
            z = flip3(T, f)
            if h(z) > h(f) and h(z) <= Hmax:
                T2 = (T - {f}) | {z}
                if T2 not in seen: seen.add(T2); stack.append(T2); cons.add(z)
    th = [9, 19, 37, 75, 151, 301]
    out(partie='compte', hauteur_max=Hmax, constituants=len(cons), tuiles=len(seen), par_seuil=[(t, sum(1 for v in cons if h(v) <= t)) for t in th if t <= Hmax], duree_s=round(time.time() - t0, 1))

# ------------------------------------------------------------------ T36 (c) : polynome
def poly():
    p = lambda c: 8 * c ** 4 - 8 * c ** 2 - c + 1
    grid = [Q(k, 4000) for k in range(0, 1001)]
    vals = [p(c) for c in grid]
    dec = all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))
    out(partie='polynome_T36c', p0=str(p(Q(0))), p_quart=str(p(Q(1, 4))), min_sur_grille=str(min(vals)), decroissant_sur_grille=dec,
        derivee_max_sur_0_quart=str(max(32 * c ** 3 - 16 * c - 1 for c in grid)))

if __name__ == '__main__':
    a = sys.argv[1:]; f = a[0]; args = [int(x) if x.lstrip('-').isdigit() else x for x in a[1:]]
    {'P1': P1, 'P2': P2, 'p19': p19, 'P3a': P3a, 'P3b': P3b, 'P4': P4, 'P5': P5, 'P7P9': P7P9, 'P8P10': P8P10, 'P8m': P8m, 'P12P13': P12P13,
     'P6': P6, 'P11': P11, 'lemmeA': lemmeA, 'obs': observateurs, 'compte': compte, 'poly': poly}[f](*args)
