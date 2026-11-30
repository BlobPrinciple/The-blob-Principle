#!/usr/bin/env python3
"""Contre-audit de X-39. Code ecrit a neuf, Python pur (ni numpy, ni aucun fichier du laboratoire).
Racine R = base e0..e4 ; <a,b> = 2 sum a_i b_i - (sum a)(sum b) ; lies : produit -1 ;
retourner f dans T : f'' = (somme des quatre autres) - f ; hauteur vue d'une tuile de somme S : -<x,S>/3.
Sous-commandes : base | q1 | q3 | q4q9 | q5 | q6 | q7 n g graine0 | bilan fichiers...
"""
import sys, json, math, random, itertools, time

def pr(a, b):
    return 2 * (a[0]*b[0] + a[1]*b[1] + a[2]*b[2] + a[3]*b[3] + a[4]*b[4]) - sum(a) * sum(b)
E = [tuple(1 if i == j else 0 for j in range(5)) for i in range(5)]
R = frozenset(E)
def tot(T): return tuple(sum(c) for c in zip(*T))
def flip_vec(T, f):
    s = tot(T); return tuple(si - 2 * fi for si, fi in zip(s, f))
def flip(T, f): return frozenset((set(T) - {f}) | {flip_vec(T, f)})
def ht(x, S=None):
    if S is None: return sum(x)
    v = -pr(x, S); assert v % 3 == 0; return v // 3
def out(d): print(json.dumps(d, ensure_ascii=False), flush=True)

def ball(T0, d):
    """Parcours en largeur des tuiles (ensembles) a d pas au plus de T0 : {tuile: distance}."""
    seen = {T0: 0}; fr = [T0]
    for k in range(1, d + 1):
        nf = []
        for T in fr:
            for f in T:
                U = flip(T, f)
                if U not in seen: seen[U] = k; nf.append(U)
        fr = nf
    return seen

def gates_bfs(d, T0=R):
    """Pour chaque constituant vu : liste des tuiles les plus proches de T0 qui le contiennent, et leur distance."""
    B = ball(T0, d); g = {}
    for T, k in B.items():
        for x in T:
            if x not in g or k < g[x][1]: g[x] = ([T], k)
            elif k == g[x][1]: g[x][0].append(T)
    return g, B

def gate_desc(T, u, S=None):
    """Tuile-porte de u par descente (C1) : retourner tout membre v != u dont l'autre cote est plus bas."""
    T = frozenset(T)
    while True:
        lower = [v for v in T if v != u and ht(flip_vec(T, v), S) < ht(v, S)]
        if not lower: return T
        T = flip(T, max(lower))

def is_tile_of_A(X, cap=400):
    """X (5 vecteurs) est-il une tuile du tissu A ? Descente vers R par retournements (involutions)."""
    T = frozenset(X)
    for _ in range(cap):
        if T == R: return True
        lower = [v for v in T if ht(flip_vec(T, v)) < ht(v)]
        if not lower: return False
        T = flip(T, lower[0])
    return False

# ---------------------------------------------------------------- base : faits elementaires
def part_base():
    n = [tuple(2 if j == i else -1 for j in range(5)) for i in range(5)]
    ok_n = all(pr(E[j], n[i]) == (6 if i == j else 0) for i in range(5) for j in range(5))
    ok_nn = all(pr(n[i], n[j]) == (12 if i == j else -6) for i in range(5) for j in range(5))
    # P_sigma conserve le produit et envoie les tuiles de la boule de rayon 5 sur des tuiles de cette boule
    B = ball(R, 5); tiles = set(B); bad = 0; perms = list(itertools.permutations(range(5)))
    rng = random.Random(1)
    for sg in rng.sample(perms, 12):
        P = lambda v: tuple(v[sg.index(k)] for k in range(5))  # P e_i = e_sigma(i)
        for T in tiles:
            if frozenset(P(v) for v in T) not in tiles: bad += 1
    # de Sitter : pour deux vecteurs de carre 1, <X-Y,X-Y> = 2 - 2<X,Y>
    out(dict(controle='base', murs_produits_6_0=ok_n, murs_produits_12_m6=ok_nn, tuiles_boule_5=len(tiles), permutations_testees=12,
             tuiles_non_envoyees_sur_une_tuile=bad))

# ---------------------------------------------------------------- Q1 : T42 (a) et (c)
def refl(i, v):
    """s_i(v) = v - (<v,n_i>/6) n_i, et <v,n_i> = 6 v_i."""
    c = v[i]; return tuple(v[j] - c * (2 if j == i else -1) for j in range(5))

def ordered_ball(d):
    """Tuiles ordonnees par position (t_i = w e_i) et mot w (positions retournees, dans l'ordre)."""
    T0 = tuple(E); seen = {frozenset(T0): (T0, [])}; fr = [T0]
    for _ in range(d):
        nf = []
        for T in fr:
            w = seen[frozenset(T)][1]
            for i in range(5):
                z = tuple(sum(T[j][k] for j in range(5) if j != i) - T[i][k] for k in range(5))
                U = T[:i] + (z,) + T[i + 1:]
                if frozenset(U) not in seen: seen[frozenset(U)] = (U, w + [i]); nf.append(U)
        fr = nf
    return seen

def part_q1():
    g, B = gates_bfs(4); C = sorted(g); assert len(C) == 300
    rng = random.Random(3901); tri = exc = 0
    for _ in range(2000):
        x, y = rng.sample(C, 2)
        for a, b in ((x, y), (y, x)):
            T = g[a][0][0]
            if b in T: T = flip(T, b)
            S = tot(T); tri += 1
            exc += not (a in T and b not in T and ht(a, S) == 1 and ht(b, S) >= 3)
    out(dict(controle='Q1 (i), T42 (c)', constituants=len(C), essais=tri, exceptions=exc))
    OB = ordered_ball(6); idx = {}
    for key, (T, w) in OB.items():
        for v in T: idx.setdefault(v, []).append(key)
    linked = [(x, y) for x, y in itertools.combinations(C, 2) if pr(x, y) == -1]
    test = rng.sample(linked, 250); ok = 0; badl = []; t4 = list(ball(R, 3))
    for x, y in test:
        key = next(k for k in idx[x] if y in k); T, w = OB[key]
        i, j = T.index(x), T.index(y)
        def M(v, w=w, i=i, j=j):
            for p in w: v = refl(p, v)          # w^-1 = s_ik ... s_i1 : on applique d'abord s_i1
            v = list(v); v[i], v[j] = v[j], v[i]; v = tuple(v)   # P_tau
            for p in reversed(w): v = refl(p, v)
            return v
        # contrôle que T est bien w R : w e_k = T[k]
        def W(v, w=w):
            for p in reversed(w): v = refl(p, v)
            return v
        assert all(W(E[k]) == T[k] for k in range(5))
        im = [M(e) for e in E]
        c1 = M(x) == y and M(y) == x
        c2 = all(pr(im[a], im[b]) == pr(E[a], E[b]) for a in range(5) for b in range(5))
        c3 = all(is_tile_of_A([M(v) for v in U]) for U in t4)
        ok += c1 and c2 and c3
    out(dict(controle='Q1 (ii), T42 (a), symetrie w P_tau w^-1 construite par reflexions', paires_liees_parmi_les_300=len(linked),
             paires_testees=len(test), conformes=ok, tuiles_testees_par_paire=len(t4)))

# ---------------------------------------------------------------- Q3 : T43 (d)
def part_q3():
    g, B = gates_bfs(5); n = exc = 0; nonuniq = sum(1 for x in g if g[x][1] <= 5 and len(g[x][0]) > 1)
    for x, (Ts, k) in g.items():
        if k == 0: continue
        T = Ts[0]
        for f in T:
            if f == x: continue
            n += 1; R2 = flip(T, f)
            g2 = {}
            for U, kk in ball(R2, 1).items():
                if f in U: g2.setdefault(kk, []).append(U)
            kmin = min(g2); S = tot(R2)
            exc += not (kmin == 1 and g2[kmin] == [T] and x in T and ht(x, S) == 1 and ht(f, S) == 3)
    out(dict(controle='Q3, T43 (d)', couples_parent_enfant=n, exceptions=exc, tuiles_portes_non_uniques=nonuniq))

# ---------------------------------------------------------------- regle ou toutes les cellules enfantent (Q4, Q9)
def nullvec(C):
    """Vecteur entier orthogonal (pour le produit) aux quatre vecteurs de C, par elimination exacte."""
    from fractions import Fraction as F
    M = [[F(2 * c[j] - sum(c)) for j in range(5)] for c in C]   # <c, v> = sum_j (2 c_j - sum c) v_j
    piv = []; r = 0
    for col in range(5):
        p = next((i for i in range(r, 4) if M[i][col] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [v / M[r][col] for v in M[r]]
        for i in range(4):
            if i != r and M[i][col] != 0:
                fct = M[i][col]; M[i] = [a - fct * b for a, b in zip(M[i], M[r])]
        piv.append(col); r += 1
    free = [c for c in range(5) if c not in piv]; assert len(free) == 1
    v = [F(0)] * 5; v[free[0]] = F(1)
    for i, c in enumerate(piv): v[c] = -M[i][free[0]]
    den = 1
    for t in v: den = den * t.denominator // math.gcd(den, t.denominator)
    w = [int(t * den) for t in v]; gg = 0
    for t in w: gg = math.gcd(gg, abs(t))
    return tuple(t // gg for t in w)

def sides(C):
    s = tot(C); n = nullvec(C); q = pr(n, n); k2 = 12 // q if q and 12 % q == 0 else None
    k = math.isqrt(k2) if k2 else None
    assert k2 and k * k == k2, ('cotes non entiers', C)
    a = tuple((si + k * ni) for si, ni in zip(s, n)); b = tuple((si - k * ni) for si, ni in zip(s, n))
    assert all(t % 2 == 0 for t in a + b); a = tuple(t // 2 for t in a); b = tuple(t // 2 for t in b)
    assert pr(a, a) == 1 and all(pr(a, c) == -1 for c in C) and pr(b, b) == 1 and all(pr(b, c) == -1 for c in C)
    return a, b

class Born:
    def __init__(self):
        self.L = []; self.nb = {}; self.gen = {}; self.free = {}; self.cells = 0
    def birth(self, z, g):
        assert z not in self.gen
        nbrs = []
        for y in self.L:
            p = pr(z, y)
            assert p <= -1, ('chevauchement', z, y)
            if p == -1: nbrs.append(y)
        self.L.append(z); self.gen[z] = g; self.nb[z] = set(nbrs)
        for y in nbrs: self.nb[y].add(z)
        self.free.pop(z, None); newcells = 0
        for c3 in itertools.combinations(nbrs, 3):
            if pr(c3[0], c3[1]) == -1 and pr(c3[0], c3[2]) == -1 and pr(c3[1], c3[2]) == -1:
                newcells += 1; C = list(c3) + [z]
                for s in sides(C):
                    if s not in self.gen: self.free.setdefault(s, set()).update(C)
        self.cells += newcells
        return nbrs, newcells

def part_q4q9(P=6):
    t0 = time.time(); Bn = Born()
    for e in E: Bn.birth(e, 0)
    res = []
    for p in range(1, P + 1):
        cand = sorted(Bn.free); closures = 0; cells = 0
        for z in cand:
            nbrs, nc = Bn.birth(z, p); closures += len(nbrs) - 4; cells += nc
        res.append(dict(palier=p, naissances=len(cand), fermetures=closures, taux=round(closures / len(cand), 4),
                        cellules_nouvelles=cells, cellules_au_dela_des_quatre_par_naissance=cells - 4 * len(cand)))
    out(dict(controle='Q9, regle ou toutes les cellules enfantent', paliers=res, naissances=sum(r['naissances'] for r in res),
             fermetures=sum(r['fermetures'] for r in res), duree_s=round(time.time() - t0, 1)))
    # liens totaux : 10 (racine) + 4 par naissance + fermetures
    links = sum(len(s) for s in Bn.nb.values()) // 2
    out(dict(controle='Q9, recomptage des liens', liens_totaux=links, attendu_10_plus_4N_plus_fermetures=10 + 4 * sum(r['naissances'] for r in res) + sum(r['fermetures'] for r in res)))
    # Q4 : palier = rho (tuiles-portes par descente), h >= 1 + 2 rho, paliers 1 a 5 (et 6 si P = 6)
    rho = {e: 0 for e in E}; n = exc = exh = 0; order = sorted((x for x in Bn.L if x not in R), key=ht)
    gB, BB = gates_bfs(7); cross = crossbad = 0
    for x in order:
        nb_old = [y for y in Bn.nb[x] if Bn.gen[y] < Bn.gen[x]]
        cell = next(c for c in itertools.combinations(nb_old, 4) if all(pr(a, b) == -1 for a, b in itertools.combinations(c, 2)))
        T = gate_desc(frozenset(cell) | {x}, x); par = [f for f in T if f != x]
        if x in gB and gB[x][1] <= 7:
            cross += 1; crossbad += not (len(gB[x][0]) == 1 and gB[x][0][0] == T)
        assert all(f in rho for f in par)
        rho[x] = 1 + max(rho[f] for f in par); n += 1
        exc += rho[x] != Bn.gen[x]; exh += ht(x) < 1 + 2 * rho[x]
    out(dict(controle='Q4, T43 (b)', paliers=f'1 a {P}', constituants=n, palier_different_de_rho=exc, hauteur_sous_1_plus_2rho=exh,
             tuile_porte_par_descente_comparee_au_parcours_en_largeur=cross, desaccords=crossbad, duree_s=round(time.time() - t0, 1)))
    # hauteur moyenne (log) par palier sous cette regle : facteur par palier
    lm = [sum(math.log(ht(x)) for x in Bn.L if Bn.gen[x] == p) / sum(1 for x in Bn.L if Bn.gen[x] == p) for p in range(P + 1)]
    out(dict(controle='hauteur sous la regle ou toutes les cellules enfantent', moyenne_ln_h_par_palier=[round(v, 4) for v in lm],
             pentes=[round(lm[p] - lm[p - 1], 4) for p in range(2, P + 1)]))

# ---------------------------------------------------------------- Q5 : T43 (c)
def part_q5(npairs=150):
    g, B = gates_bfs(5); par = {x: ([f for f in g[x][0][0] if f != x] if g[x][1] else []) for x in g}; memo = {}
    def anc(x):
        if x not in memo:
            s = set()
            for f in par[x]: s.add(f); s |= anc(f)
            memo[x] = s
        return memo[x]
    def realize(x, y):
        seq = sorted(anc(x) - R, key=ht) + [x]; seq += sorted(anc(y) - R - set(seq), key=ht) + [y]
        born = list(E); bset = set(E)
        for z in seq:
            if z in bset: return 'deja ne'
            P = par[z]
            if not all(f in bset for f in P): return 'parent non ne'
            if not all(pr(a, b) == -1 for a, b in itertools.combinations(P, 2)): return 'pas une cellule'
            if not all(pr(z, f) == -1 for f in P): return 'pas un cote'
            if any(pr(z, b) > -1 for b in born): return 'chevauchement'
            born.append(z); bset.add(z)
        return born.index(x) < born.index(y)
    C = sorted(x for x in g if g[x][1] >= 1); rng = random.Random(3905); pairs = []; rej = 0
    while len(pairs) < npairs:
        x, y = rng.sample(C, 2)
        if x in anc(y) or y in anc(x): rej += 1; continue
        pairs.append((x, y))
    exc = sum(1 for x, y in pairs if not (realize(x, y) is True and realize(y, x) is True))
    maxanc = max(len(anc(x) - R) for x in C)
    out(dict(controle='Q5, T43 (c), hors de R', constituants=len(C), paires=len(pairs), ecartees_car_en_ascendance=rej, exceptions=exc, plus_grand_nombre_d_ancetres_hors_R=maxanc))
    # la population scellee contient aussi R (distance 0) : paires incomparables avec un membre de R
    allc = sorted(g); incR = sum(1 for r in E for y in allc if y != r and r not in anc(y) and y not in R)
    e0pp = flip_vec(R, E[0])
    out(dict(controle='Q5, contre-exemple a T43 (c) tel qu ecrit', population_scellee_distance_0_a_5=len(allc),
             couples_membre_de_R_et_hors_R_sans_ascendance=incR, exemple=dict(x=list(E[0]), y=list(e0pp), parents_de_y=[list(f) for f in par[e0pp]],
             x_ancetre_de_y=E[0] in anc(e0pp), remarque='x est dans R : il est ne au depart de toute realisation qui part de R ; y ne peut naitre avant lui')))

# ---------------------------------------------------------------- Q6
def part_q6():
    g, B = gates_bfs(4); C = sorted(g); a1 = flip_vec(R, E[0]); T1 = flip(R, E[0]); T2 = flip(T1, E[1])
    for name, T, d in (('un pas', T1, 1), ('deux pas', T2, 2), ('trois pas, trois positions', flip(T2, E[2]), 3), ('trois pas, retour', flip(T2, a1), 3)):
        assert B[T] == d; S = tot(T); hs = {x: ht(x, S) for x in C}; inv = eq = n = 0
        for x, y in itertools.combinations(C, 2):
            d0 = ht(x) - ht(y); d1 = hs[x] - hs[y]; n += 1; inv += d0 * d1 < 0; eq += d0 * d1 == 0
        out(dict(controle='Q6', tuile=name, paires=n, renversees=inv, part=round(inv / n, 4), egalite_d_un_cote=eq, part_hors_egalites=round(inv / (n - eq), 4)))
    # meme mesure sur la boule a cinq pas : la part depend de l'echantillon
    g5, B5 = gates_bfs(5); C5 = sorted(g5); S = tot(T1); inv = n = 0
    h1 = {x: ht(x, S) for x in C5}
    for x, y in itertools.combinations(C5, 2):
        n += 1; inv += (ht(x) - ht(y)) * (h1[x] - h1[y]) < 0
    out(dict(controle='Q6 sur les 990 constituants a cinq pas', tuile='un pas', paires=n, part=round(inv / n, 4)))

# ---------------------------------------------------------------- Q7 : regle de T35 reimplantee
def gate_ok(Tz, z):
    """Tz est la tuile-porte de z (depuis R) : aucun membre v != z n'a un autre cote plus bas (C1, C3 bis)."""
    return all(ht(flip_vec(Tz, v)) > ht(v) for v in Tz if v != z)

def own_daughters(T, c, born):
    res = []
    for m in sorted(T):
        if m == c: continue
        z = flip_vec(T, m)
        if z in born: continue
        Tz = flip(T, m)
        if gate_ok(Tz, z): res.append((z, m, Tz))
    return res

def matching(cands, rng):
    keys = list(cands); rng.shuffle(keys); mz = {}; mc = {}
    def aug(c, seen):
        opts = [t[0] for t in cands[c]]; rng.shuffle(opts)
        for z in opts:
            if z in seen: continue
            seen.add(z)
            if z not in mz or aug(mz[z], seen): mz[z] = c; mc[c] = z; return True
        return False
    for c in keys: aug(c, set())
    return mc

def part_q7(n, G, s0):
    for seed in range(s0, s0 + n):
        rng = random.Random(10000 + seed); t0 = time.time(); born = {}; L = []; nb = {}
        def birth(z, gg):
            k = 0
            for y in L:
                p = pr(z, y); assert p <= -1, 'chevauchement'
                if p == -1: k += 1; nb[y] += 1
            nb[z] = k; L.append(z); born[z] = gg; return k
        birth(E[1], 0); birth(E[2], 1); birth(E[3], 2); birth(E[4], 2)
        a = E[0]; b = flip_vec(R, E[0]); ma, mb = rng.sample(E[1:], 2)
        tile = {e: R for e in E}; tile[b] = flip(R, a); last = {ma: a, mb: b}
        N = [1, 2, 4]; cl = [0, 0, 0]; lh = [0.0, 0.0, 0.0]
        c3 = birth(a, 3) - 4 + birth(b, 3) - 4; N.append(len(L)); cl.append(c3); lh.append((math.log(ht(a)) + math.log(ht(b))) / 2)
        blocked = None
        for gg in range(4, G + 1):
            cand = {}
            for c in L:
                if c in last:
                    l = last[c]; cand[c] = [t for t in own_daughters(tile[l], l, born) if t[1] != c]
                else: cand[c] = own_daughters(tile[c], c, born)
            choice = {}
            if gg == 4:
                mc = matching(cand, rng)
                for c, z in mc.items(): choice[c] = next(t for t in cand[c] if t[0] == z)
            else:
                taken = set(); order = list(cand); rng.shuffle(order)
                for c in order:
                    lib = [t for t in cand[c] if t[0] not in taken]
                    if lib: t = rng.choice(lib); choice[c] = t; taken.add(t[0])
            if len(choice) < len(cand): blocked = gg; break
            for c, (z, m, Tz) in choice.items():
                assert c in Tz and m not in Tz
                tile[z] = Tz; last[c] = z
            cg = 0; lg = 0.0
            for c, (z, m, Tz) in choice.items(): cg += birth(z, gg) - 4; lg += math.log(ht(z))
            N.append(len(L)); cl.append(cg); lh.append(lg / len(choice))
        links = sum(nb.values()) // 2
        out(dict(controle='Q7', graine=10000 + seed, N=N, fermetures=cl, moyenne_ln_h=[round(v, 5) for v in lh], blocage=blocked,
                 liens_totaux=links, liens_attendus_6_plus_4_naissances_plus_fermetures=6 + 4 * (len(L) - 4) + sum(cl), duree_s=round(time.time() - t0, 1)))

def regress(xs, ys):
    mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys)); syy = sum((y - my) ** 2 for y in ys)
    return sxy / sxx, sxy * sxy / (sxx * syy)

def part_bilan(files):
    for f in files:
        rows = [json.loads(l) for l in open(f) if l.strip()]
        rows = [r for r in rows if r.get('clause') == 'Q7Q8' or r.get('controle') == 'Q7']
        if not rows: continue
        G = min(len(r['N']) for r in rows) - 1
        att = [1, 2, 4, 6] + [3 * 2 ** (g - 2) for g in range(4, G + 1)]; bg = [1] + [att[g] - att[g - 1] for g in range(1, G + 1)]
        cl = [r['fermetures'] for r in rows]
        rate = [round(sum(c[g] for c in cl) / (len(rows) * bg[g]), 4) for g in range(G + 1)]
        cum = {g: [round(sum(c[:g + 1]) / att[g], 4) for c in cl] for g in (10, 11, 12) if g <= G}
        tots = [sum(c[:G + 1]) for c in cl]
        key = 'moyenne_ln_hauteur' if 'moyenne_ln_hauteur' in rows[0] else 'moyenne_ln_h'
        m = [sum(r[key][g] for r in rows) / len(rows) for g in range(G + 1)]
        xs = list(range(6, G + 1)); sl, r2 = regress(xs, [m[g] for g in xs])
        out(dict(bilan=f.split('/')[-1], tirages=len(rows), generations=G, suites_exactes=sum(1 for r in rows if r['N'][:G + 1] == att),
                 blocages=sum(1 for r in rows if r.get('blocage')), premiere_generation_avec_fermeture=min(next(g for g, c in enumerate(cc) if c) for cc in cl),
                 taux_par_generation=rate, fermetures_cumulees_sur_N={g: [min(v), max(v)] for g, v in cum.items()},
                 fermetures_totales_min_max=[min(tots), max(tots)], pente_ln_h=round(sl, 4), R2=round(r2, 6), facteur=round(math.exp(sl), 4),
                 exposant=round(sl / math.log(2), 4)))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'base': lambda: part_base(), 'q1': lambda: part_q1(), 'q3': lambda: part_q3(), 'q4q9': lambda: part_q4q9(int(a[1]) if len(a) > 1 else 6),
     'q5': lambda: part_q5(int(a[1]) if len(a) > 1 else 150), 'q6': lambda: part_q6(),
     'q7': lambda: part_q7(int(a[1]), int(a[2]), int(a[3])), 'bilan': lambda: part_bilan(a[1:])}[a[0]]()
