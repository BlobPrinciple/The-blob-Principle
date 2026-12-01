#!/usr/bin/env python3
"""Contre-audit de X-40. Code ecrit a neuf ; il n'importe aucun programme du laboratoire.
Entiers exacts de Python. numpy ne sert qu'a un filtre modulo un nombre premier (p = 1 000 003) pour trouver
les candidats a un lien ; chaque lien est ensuite verifie en entiers exacts (produit = -1).
Racine R = e0..e4 ; <a,b> = 2 sum a_i b_i - (sum a)(sum b) ; lies : produit -1 ; hauteur h(x) = somme des coordonnees.
Retourner f dans T : f'' = (somme des quatre autres) - f.
Les cotes d'une cellule sont calcules par elimination de Gauss en fractions (noyau de la matrice des produits),
puis verifies (produit -1 avec les quatre membres, carre 1).
Sous-commandes :
  paliers n                 regle ou toutes les cellules enfantent, paliers 0..n (A2, E)
  hasard regle n s0 B       ensembles clos par ascendance tires par mes regles 'ancetres' ou 'avide' (A3, A4)
  construit                 la construction de deux anneaux du carnet (A4)
  S3 d                      descentes des tuiles jusqu'a la distance d (B)
  T46                       mur synchrone : toutes les histoires, deux variantes de meres (C)
  mur n s0 S [depart]       mur asynchrone, n graines, S balayages ; depart 'six' (K, a, b) ou 'R' (D, F)
  bilanmur fichiers...      bilan
  T44 n G s0                T44 de X-39 sous la regle de T35, recodee (J)
  barreaux                  arithmetique de la section 422 et de la table 415.4 de X-39 (F)
Contre-auditeur independant (IA), 1er decembre 2026."""
import sys, json, math, random, itertools, time
from fractions import Fraction
from collections import Counter
import numpy as np

comb = itertools.combinations
PM = 1000003

def pr(a, b):
    return 2 * (a[0]*b[0] + a[1]*b[1] + a[2]*b[2] + a[3]*b[3] + a[4]*b[4]) - sum(a) * sum(b)
E = [tuple(1 if i == j else 0 for j in range(5)) for i in range(5)]
R = frozenset(E)
def tot(T): return tuple(sum(c) for c in zip(*T))
def other(T, f):
    s = tot(T); return tuple(si - 2 * fi for si, fi in zip(s, f))
def flip(T, f): return frozenset((set(T) - {f}) | {other(T, f)})
def out(d): print(json.dumps(d, ensure_ascii=False), flush=True)

def porte(T, z):
    """Tuile-porte de z : on retourne tout membre autre que z dont l'autre cote est plus bas (hauteur vue de R)."""
    T = set(T)
    while True:
        s = sum(tot(T)); mv = None
        for v in sorted(T):
            if v != z and s - 2 * sum(v) < sum(v): mv = v; break
        if mv is None: return frozenset(T)
        T = set(flip(frozenset(T), mv))

def is_descent(T, v):
    return sum(tot(T)) - 2 * sum(v) < sum(v)

def kernel_vec(rows):
    """Noyau (dimension 1 attendue) d'une matrice 4 x 5 d'entiers, par Gauss-Jordan en fractions ; vecteur entier primitif."""
    M = [[Fraction(x) for x in r] for r in rows]; piv = []; r = 0
    for c in range(5):
        p = next((i for i in range(r, 4) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [x / pv for x in M[r]]
        for i in range(4):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(5) if c not in piv]; assert len(free) == 1, 'noyau de dimension differente de 1'
    fc = free[0]; v = [Fraction(0)] * 5; v[fc] = Fraction(1)
    for i, c in enumerate(piv): v[c] = -M[i][fc]
    den = 1
    for x in v: den = den * x.denominator // math.gcd(den, x.denominator)
    w = [int(x * den) for x in v]; g = 0
    for x in w: g = math.gcd(g, abs(x))
    return tuple(x // g for x in w)

def sides(C):
    """Les deux constituants lies aux quatre membres de la cellule C."""
    rows = [[2 * c[j] - sum(c) for j in range(5)] for c in C]; n = kernel_vec(rows); q = pr(n, n)
    if q == 12: n0 = n
    elif q == 3: n0 = tuple(2 * x for x in n)
    else: raise AssertionError(('carre inattendu', q))
    s = tot(C); a = tuple(si + ni for si, ni in zip(s, n0)); b = tuple(si - ni for si, ni in zip(s, n0))
    assert all(x % 2 == 0 for x in a + b); a = tuple(x // 2 for x in a); b = tuple(x // 2 for x in b)
    for x in (a, b): assert pr(x, x) == 1 and all(pr(x, c) == -1 for c in C)
    return a, b

class Tissu:
    def __init__(self, cap=1024):
        self.L = []; self.idx = {}; self.nbr = []; self.step = []
        self.Mm = np.zeros((cap, 5), dtype=np.int64); self.Sm = np.zeros(cap, dtype=np.int64)
        self.cells = {}; self.libre = {}; self.surf = set(); self.n = {}; self.log = None
        self.tiles_open = {}; self.tiles_born = 0; self.tiles_closed = 0; self.delays = Counter(); self.cells_of = {}
        self.kc = Counter(); self.Fsum = 0; self.bchk = 0; self.bexc = 0; self.bskip = 0; self.ups = []; self.maxk = 0
        self.double_after = []  # charge du lien commun apres une double fermeture
    def linked(self, x):
        N = len(self.L)
        if N == 0: return []
        if N >= self.Mm.shape[0]:
            self.Mm = np.vstack([self.Mm, np.zeros_like(self.Mm)]); self.Sm = np.concatenate([self.Sm, np.zeros_like(self.Sm)])
        xr = np.array([c % PM for c in x], dtype=np.int64); sx = sum(x) % PM
        v = (2 * (self.Mm[:N] @ xr) - self.Sm[:N] * sx) % PM
        return [int(j) for j in np.nonzero(v == PM - 1)[0] if pr(self.L[int(j)], x) == -1]
    def _chg(self, key, d):
        for a, b in comb(sorted(key), 2):
            self.n[(a, b)] = self.n.get((a, b), 0) + d
            if self.log is not None: self.log[(a, b)] = self.log.get((a, b), 0) + d
    def charge(self, a, b): return 6 - self.n.get((a, b) if a < b else (b, a), 0)
    def parents_of(self, x):
        """Parents de x (vecteurs), par descente depuis une cellule nee dont x est un cote libre."""
        key = next(iter(self.libre[x])); T = porte(frozenset(self.L[a] for a in key) | {x}, x)
        return T - {x}, T
    def nait(self, x, st, check=True):
        i = len(self.L); assert x not in self.idx
        pre = None
        if check and x in self.libre and x not in R:
            Pv, Tz = self.parents_of(x)
            if all(p in self.idx for p in Pv): pre = sorted(self.idx[p] for p in Pv)
        nb = self.linked(x)
        self.L.append(x); self.idx[x] = i; self.nbr.append(set(nb)); self.step.append(st); self.cells_of[i] = []
        self.Mm[i] = [c % PM for c in x]; self.Sm[i] = sum(x) % PM
        for j in nb: self.nbr[j].add(i)
        self.log = {} if pre is not None else None
        for key in self.libre.pop(x, ()):
            c = self.cells[key]; c[2] += 1
            if c[2] == 1: self.surf.add(key); self._chg(key, 1)
            elif c[2] == 2: self.surf.discard(key); self._chg(key, -1)
        nbs = sorted(nb)
        for a, b, c in comb(nbs, 3):
            if b in self.nbr[a] and c in self.nbr[a] and c in self.nbr[b]:
                key = frozenset((a, b, c, i)); s1, s2 = sides([self.L[a], self.L[b], self.L[c], x])
                k = (s1 in self.idx) + (s2 in self.idx); self.cells[key] = [s1, s2, k]
                for m in key: self.cells_of[m].append(key)
                for s in (s1, s2):
                    if s not in self.idx: self.libre.setdefault(s, set()).add(key)
                if k == 1: self.surf.add(key); self._chg(key, 1)
        for q in comb(nbs, 4):
            if all(bb in self.nbr[aa] for aa, bb in comb(q, 2)): self.tiles_open[frozenset(q + (i,))] = st; self.tiles_born += 1
        if pre is not None:
            P = pre; part = [v for v in nb if v not in P]; k = len(part); self.kc[k] += 1; self.Fsum += k; self.maxk = max(self.maxk, k)
            ok = all(p in nb for p in P); tau = {}
            for v in part:
                t = [p for p in P if p in self.nbr[v]]
                if len(t) != 3: ok = False
                tau[v] = t
            exp_new = {}; exp_d = {}
            if ok:
                for p in P: exp_new[(p, i)] = 3 - sum(1 for v in part if p in tau[v])
                for v in part: exp_new[(v, i)] = 3
                for p, q in comb(P, 2):
                    d = -1 + sum(1 for v in part if p in tau[v] and q in tau[v])
                    if d: exp_d[(p, q)] = d
                for v in part:
                    for t in tau[v]: exp_d[(min(v, t), max(v, t))] = exp_d.get((min(v, t), max(v, t)), 0) - 1
                act_d = {l: -d for l, d in self.log.items() if d and i not in l}
                act_new = {l: 6 - self.n.get(l, 0) for l in self.log if i in l}
                ok = (act_d == exp_d) and all(act_new.get(l) == c for l, c in exp_new.items()) and len(act_new) == len(exp_new)
                ups = [l for l, d in act_d.items() if d > 0]
                if ups: self.ups.append((k, [self.charge(*l) for l in ups]))
                if k == 2:
                    com = [l for l in comb(P, 2) if all(l[0] in tau[v] and l[1] in tau[v] for v in part)]
                    self.double_after.append([self.charge(*l) for l in com])
            self.bchk += 1; self.bexc += (not ok)
        elif check: self.bskip += 1
        self.log = None
        return nb
    def close_tiles(self, st):
        rest = {}
        for T, s0 in self.tiles_open.items():
            if all(self.cells[frozenset(c)][2] == 2 for c in comb(sorted(T), 4)): self.tiles_closed += 1; self.delays[st - s0] += 1
            else: rest[T] = s0
        self.tiles_open = rest
    def F_brut(self):
        """Anneaux fermes, comptes a la main : triples tous lies dont les voisins communs nes sont six."""
        F = 0; mx = 0
        for a in range(len(self.L)):
            for b in self.nbr[a]:
                if b <= a: continue
                for c in self.nbr[a] & self.nbr[b]:
                    if c <= b: continue
                    k = len(self.nbr[a] & self.nbr[b] & self.nbr[c]); mx = max(mx, k); F += (k == 6)
        return F, mx
    def etat(self, st, brut=True):
        N = len(self.L); links = 0; spec = Counter(); gauss = 0
        for a in range(N):
            s = 0
            for b in self.nbr[a]:
                c = self.charge(a, b); s += c
                if a < b: spec[c] += 1; links += 1
            gauss += (s != 12)
        F, mx = self.F_brut() if brut else (self.Fsum, None)
        d = dict(etape=st, N=N, liens=links, quatreN_moins_10_plus_F=4 * N - 10 + F, surface=len(self.surf), troisN_moins_10_plus_F=3 * N - 10 + F, F_brut=F,
                 F_par_les_naissances=self.Fsum, plus_grand_nombre_de_voisins_communs_d_un_triple=mx, sommes_differentes_de_12=gauss,
                 spectre={str(c): v for c, v in sorted(spec.items(), reverse=True)}, plus_grande_charge=max(spec) if spec else None, plus_petite_charge=min(spec) if spec else None,
                 tuiles_nees=self.tiles_born, tuiles_fermees=self.tiles_closed)
        return d

# ------------------------------------------------------------------------------------------------ A2, E : toutes les cellules
def run_paliers(n):
    t0 = time.time(); Ti = Tissu(cap=8192)
    for e in E: Ti.nait(e, 0)
    Ti.close_tiles(0); res = []; rac = [(a, b) for a, b in comb(range(5), 2)]
    for p in range(1, n + 1):
        places = sorted(Ti.libre)
        for z in places: Ti.nait(z, p)
        Ti.close_tiles(p); e = Ti.etat(p); sp = {int(k): v for k, v in e['spectre'].items()}; L = e['liens']
        e.update(naissances=len(places), part_pos=round(sum(v for c, v in sp.items() if c > 0) / L, 4), part_nulle=round(sp.get(0, 0) / L, 4),
                 part_neg=round(sum(v for c, v in sp.items() if c < 0) / L, 4), part_neg_ou_nulle=round(sum(v for c, v in sp.items() if c <= 0) / L, 4),
                 charge_moyenne=round(sum(c * v for c, v in sp.items()) / L, 4), charges_liens_racine=sorted({Ti.charge(a, b) for a, b in rac}),
                 part_tuiles_fermees=round(Ti.tiles_closed / Ti.tiles_born, 4), moyenne_ln_h_des_nees=round(sum(math.log(sum(z)) for z in places) / len(places), 4))
        if p == n:
            ages = {}
            for a in range(len(Ti.L)):
                for b in Ti.nbr[a]:
                    if a < b: ages.setdefault(p - max(Ti.step[a], Ti.step[b]), Counter())[Ti.charge(a, b)] += 1
            e['charges_par_age'] = {str(k): {str(c): v for c, v in sorted(cc.items(), reverse=True)} for k, cc in sorted(ages.items())}
        out(dict(partie='paliers', **e))
    out(dict(partie='paliers_bilan', naissances_controlees_b=Ti.bchk, exceptions_b=Ti.bexc, naissances_non_controlees=Ti.bskip, anneaux_par_naissance={str(k): v for k, v in sorted(Ti.kc.items())},
             delais_fermeture_tuiles={str(k): v for k, v in sorted(Ti.delays.items())}, charges_qui_montent=len(Ti.ups), duree_s=round(time.time() - t0, 1)))

# ------------------------------------------------------------------------------------------------ A3, A4 : ensembles tires par mes regles
def ancestry(x, T, born, order, seen):
    """Ascendance de x (T : une tuile qui le contient) : parents avant enfants."""
    if x in born or x in seen: return
    if x not in R:
        Tp = porte(T, x)
        for p in sorted(Tp - {x}): ancestry(p, Tp, born, order, seen)
    seen.add(x); order.append(x)

def run_hasard(regle, n, s0, B):
    for seed in range(s0, s0 + n):
        rng = random.Random(10000 + seed); t0 = time.time(); Ti = Tissu(cap=4096); par = {}
        for e in E: Ti.nait(e, 0)
        b = 0; reperes = []
        while b < B:
            if regle == 'ancetres':
                T = R
                for _ in range(rng.randint(1, 14)): T = flip(T, rng.choice(sorted(T)))
                x = rng.choice(sorted(T))
                if x in Ti.idx: continue
                order = []; ancestry(x, T, Ti.idx, order, set())
                for y in order:
                    if y not in Ti.idx and b < B: b += 1; Ti.nait(y, b)
            elif regle == 'cousines':  # une place au hasard ; on fait naitre d'abord ses cousines possibles (et leur ascendance), puis elle
                cands = []
                for z in Ti.libre:
                    if z not in par: par[z] = Ti.parents_of(z)[0]
                    if all(p in Ti.idx for p in par[z]): cands.append(z)
                z = rng.choice(sorted(cands)); Tz = frozenset(par[z]) | {z}; order = []; seen = set()
                for p in sorted(par[z]):
                    T2 = flip(Tz, p)
                    if is_descent(T2, z) and rng.random() < 0.9: ancestry(other(Tz, p), T2, Ti.idx, order, seen)
                ancestry(z, Tz, Ti.idx, order, seen)
                for y in order:
                    if y not in Ti.idx and b < B: b += 1; par.pop(y, None); Ti.nait(y, b)
            else:  # avide : favorise les places qui ont le plus de cellules nees (celles qui ferment des anneaux)
                cands = []
                for z in Ti.libre:
                    if z not in par: par[z] = Ti.parents_of(z)[0]
                    if all(p in Ti.idx for p in par[z]): cands.append(z)
                cands.sort()
                if rng.random() < 0.75:
                    mx = max(len(Ti.libre[z]) for z in cands); pool = [z for z in cands if len(Ti.libre[z]) == mx]
                else: pool = cands
                z = rng.choice(pool); par.pop(z, None); b += 1; Ti.nait(z, b)
            if b % 500 == 0 or b >= B:
                if not reperes or reperes[-1]['etape'] != b:
                    e = Ti.etat(b); reperes.append(dict(etape=b, ok=(e['liens'] == e['quatreN_moins_10_plus_F'] and e['surface'] == e['troisN_moins_10_plus_F'] and e['F_brut'] == e['F_par_les_naissances'] and e['sommes_differentes_de_12'] == 0),
                                                         plus_grande_charge=e['plus_grande_charge'], plus_petite_charge=e['plus_petite_charge'], voisins_communs_max=e['plus_grand_nombre_de_voisins_communs_d_un_triple']))
        out(dict(partie='hasard', regle=regle, graine=10000 + seed, naissances=b, N=len(Ti.L), controlees_b=Ti.bchk, exceptions_b=Ti.bexc, non_controlees=Ti.bskip,
                 anneaux_par_naissance={str(k): v for k, v in sorted(Ti.kc.items())}, plus_grand_k=Ti.maxk, charges_qui_montent=len(Ti.ups),
                 montees_hors_double_fermeture=sum(1 for k, c in Ti.ups if k != 2), charges_apres_montee=sorted(Counter(c for k, cs in Ti.ups for c in cs).items()),
                 charge_du_lien_commun_apres_double=sorted(Counter(c for cs in Ti.double_after for c in cs).items()), liens_communs_par_double=sorted(Counter(len(cs) for cs in Ti.double_after).items()),
                 reperes=reperes, duree_s=round(time.time() - t0, 1)))

def run_construit():
    """T3 = R retournee en a, b, a ; z = l'autre cote de T3 au-dela d'un membre de son triple ; ses deux cousines nees avant lui."""
    a, b, c = E[0], E[1], E[2]
    T1 = flip(R, a); a1 = other(R, a); T2 = flip(T1, b); T3 = flip(T2, a1)
    desc = [v for v in T3 if is_descent(T3, v)]
    triple = sorted(T3 - set(desc)); res = []
    for t in triple:
        z = other(T3, t); T4 = flip(T3, t); assert porte(T4, z) == T4
        cous = [other(T4, d) for d in desc]                                          # T4 retournee en chaque descente de T3
        order = []; seen = set()
        for v, d in zip(cous, desc): ancestry(v, flip(T4, d), {}, order, seen)
        Ti = Tissu(cap=64)
        for e in E: Ti.nait(e, 0)
        st = 0
        for y in order:
            if y not in Ti.idx: st += 1; Ti.nait(y, st)
        N0 = len(Ti.L); zin = z in Ti.idx; ups0 = len(Ti.ups)
        nb = Ti.nait(z, st + 1); e = Ti.etat(st + 1)
        res.append(dict(membre_du_triple=list(t), constituants_avant_z=N0, z_deja_ne=zin, voisins_nes_de_z=len(nb), anneaux_fermes_par_z=len(nb) - 4,
                        charge_du_lien_commun_apres=Ti.double_after, montees=Ti.ups[ups0:], exceptions_b=Ti.bexc, ok=(e['liens'] == e['quatreN_moins_10_plus_F'] and e['sommes_differentes_de_12'] == 0),
                        hauteurs_des_cousines=[sum(v) for v in cous], hauteur_de_z=sum(z)))
    out(dict(partie='construit', T3_descentes=len(desc), cas=res))

# ------------------------------------------------------------------------------------------------ B : S3
def run_S3(D):
    t0 = time.time(); dist = {R: 0}; fr = [R]
    for k in range(1, D + 1):
        nf = []
        for T in fr:
            for f in T:
                U = flip(T, f)
                if U not in dist: dist[U] = k; nf.append(U)
        fr = nf
    cnt = {d: Counter() for d in range(D + 1)}; mism = 0; rings_ok = 0; rings_bad = 0
    for T, d in dist.items():
        dd = [f for f in T if dist.get(flip(T, f), d + 1) == d - 1]; cnt[d][len(dd)] += 1
        mism += (sorted(dd) != sorted(v for v in T if is_descent(T, v)))
        if len(dd) == 2:
            tri = T - set(dd); ring = []                                             # les six tuiles qui contiennent le triple
            seen = {T}; fr2 = [T]
            while fr2:
                U = fr2.pop()
                for f in U - tri:
                    V = flip(U, f)
                    if V not in seen: seen.add(V); fr2.append(V)
            ds = sorted(dist.get(U, -1) for U in seen)
            ok = (len(seen) == 6 and ds == [d - 3, d - 2, d - 2, d - 1, d - 1, d])
            nbrs = [flip(T, f) for f in dd]; ok = ok and all(sum(1 for v in U if is_descent(U, v)) == 1 for U in nbrs)
            rings_ok += ok; rings_bad += (not ok)
    out(dict(partie='S3', profondeur=D, tuiles=[sum(cnt[d].values()) for d in range(D + 1)], par_descentes={str(k): [cnt[d][k] for d in range(D + 1)] for k in range(0, 4)},
             plus_de_trois=[sum(v for k, v in cnt[d].items() if k > 3) for d in range(D + 1)], desaccords_hauteur_distance=mism, deux_descentes_plus_lointaine_d_un_anneau_voisines_a_une_descente=rings_ok,
             autres=rings_bad, duree_s=round(time.time() - t0, 1)))

# ------------------------------------------------------------------------------------------------ C : mur synchrone
START6 = [(E[1], 0), (E[2], 1), (E[3], 2), (E[4], 2), (E[0], 3), (other(R, E[0]), 3)]

def build(hist):
    Ti = Tissu(cap=64)
    for x, g in hist: Ti.nait(x, g, check=False)
    return Ti

def wall_ok_literal(hist, z, g):
    """Permis par le mur, par simulation litterale : parents nes, puis aucune charge negative apres la naissance."""
    Ti = build(hist)
    if z not in Ti.libre: return False, None
    Pv, _ = Ti.parents_of(z)
    if not all(p in Ti.idx for p in Pv): return False, None
    P = [Ti.idx[p] for p in Pv]; Ti.nait(z, g, check=False)
    return min(Ti.charge(a, b) for a in range(len(Ti.L)) for b in Ti.nbr[a] if a < b) >= 0, P

def gen_ends(hist, g, variante):
    """Tous les etats de fin de la generation g. variante 'avant' : meres nees avant la generation ; 'toutes' : toute nee."""
    places = sorted(build(hist).libre); old = set(range(len(hist))); ends = set(); seen = set(); stats = Counter()
    def rec(added, used):
        key = (frozenset(added), frozenset(used))
        if key in seen: return
        seen.add(key); moves = []; h = hist + [(z, g) for z in added]
        for z in places:
            if z in added: continue
            ok, P = wall_ok_literal(h, z, g)
            if ok:
                for m in P:
                    if m in used or (variante == 'avant' and m not in old): continue
                    moves.append((z, m))
        if not moves: ends.add(frozenset(added)); return
        for z, m in moves: rec(added + [z], used | {m})
    rec([], frozenset()); return ends

def run_T46():
    t0 = time.time(); res = {}
    for variante in ('avant', 'toutes'):
        front = {frozenset(x for x, _ in START6): START6}; lignes = []; gels = Counter(); g = 3
        while front and g < 12:
            g += 1; nxt = {}; ngel = 0
            for key, hist in front.items():
                for S in gen_ends(hist, g, variante):
                    if not S: gels[(g - 1, len(hist))] += 1; ngel += 1; continue
                    h2 = hist + [(z, g) for z in sorted(S)]; nxt.setdefault(frozenset(x for x, _ in h2), h2)
            ann = []
            if g == 5:                                                                   # la naissance de la generation 5 ferme-t-elle un anneau ?
                for h2 in nxt.values():
                    Tk = Tissu(cap=64)
                    for x, gg in h2: Tk.nait(x, gg, check=(gg == 5))
                    ann.append(dict(Tk.kc))
            lignes.append(dict(generation=g, etats_en_debut=len(front), figes=ngel, etats_en_fin=len(nxt), tailles=sorted(Counter(len(h) for h in nxt.values()).items()), anneaux_des_naissances_g5=ann))
            front = nxt
        res[variante] = dict(par_generation=lignes, gels={'g%d_N%d' % k: v for k, v in sorted(gels.items())})
    # depuis R, toutes les cellules, sous le mur : tous les ordres au palier 1, puis le palier 2
    hist = [(e, 0) for e in E]; Ti = build(hist); pl1 = sorted(Ti.libre); ordres_ok = 0
    for perm in itertools.permutations(pl1):
        h = list(hist); k = 0
        for z in perm:
            ok, P = wall_ok_literal(h, z, 1)
            if ok: h.append((z, 1)); k += 1
        ordres_ok += (k == 5)
    h = hist + [(z, 1) for z in pl1]; Ti = build(h); pl2 = sorted(Ti.libre); perm2 = sum(1 for z in pl2 if wall_ok_literal(h, z, 2)[0])
    out(dict(partie='T46', variantes=res, depuis_R=dict(places_palier_1=len(pl1), ordres_ou_les_5_naissent=ordres_ok, ordres=math.factorial(len(pl1)), places_palier_2=len(pl2), permises_palier_2=perm2,
             charges_racine_apres_palier_1=sorted({Ti.charge(a, b) for a, b in comb(range(5), 2)})), duree_s=round(time.time() - t0, 1)))

# ------------------------------------------------------------------------------------------------ D : mur asynchrone
class Mur:
    """Tissu sous le mur asynchrone. La permission d'une place est calculee par la regle (b) et les partenaires du lemme G ;
    chaque naissance effective est ensuite controlee a la main (voisins par produits exacts, charges apres la naissance >= 0)."""
    def __init__(self, depart):
        self.T = Tissu(cap=4096); self.info = {}; self.perm_of = {}; self.watch = {}; self.ctrl_bad = 0
        for x, g in depart: self.T.nait(x, g, check=False)
        for z in list(self.T.libre): self.register(z)
    def register(self, z):
        if z in self.info: return
        Pv, Tz = self.T.parents_of(z); V = []
        for p in Pv:
            T2 = flip(Tz, p)
            if is_descent(T2, z): V.append((other(Tz, p), p))
        self.info[z] = (Pv, V, False)
        for p in Pv: self.watch.setdefault(('c', p), set()).add(z)
        for v, p in V: self.watch.setdefault(('c', v), set()).add(z)
        self.update(z)
    def allowed(self, z):
        T = self.T; Pv, V, _ = self.info[z]
        if not all(p in T.idx for p in Pv): return False
        P = [T.idx[p] for p in Pv]; part = [(T.idx[v], T.idx[p]) for v, p in V if v in T.idx]
        for a, b in comb(P, 2):
            up = sum(1 for v, p in part if p != a and p != b)                      # triples (P prive de p) qui contiennent le lien
            if T.charge(a, b) - 1 + up < 0: return False
        for v, p in part:
            for t in P:
                if t != p and T.charge(v, t) - 1 < 0: return False
        return True
    def update(self, z):
        T = self.T; Pv, V, was = self.info[z]; now = (z not in T.idx) and self.allowed(z)
        if now != was:
            self.info[z] = (Pv, V, now)
            for p in Pv:
                if p in T.idx:
                    s = self.perm_of.setdefault(T.idx[p], set())
                    (s.add if now else s.discard)(z)
        if all(p in T.idx for p in Pv):
            for a, b in comb(sorted(T.idx[p] for p in Pv), 2): self.watch.setdefault(('l', a, b), set()).add(z)
            for v, p in V:
                if v in T.idx and p in T.idx:
                    for t in Pv:
                        if t != p: self.watch.setdefault(('l',) + tuple(sorted((T.idx[v], T.idx[t]))), set()).add(z)
    def born(self, z, st):
        T = self.T; Pv, V, _ = self.info[z]; P = sorted(T.idx[p] for p in Pv); part = sorted(T.idx[v] for v, p in V if v in T.idx)
        T.log = None; before = dict(T.n); nb = T.nait(z, st)
        self.ctrl_bad += (sorted(nb) != sorted(P + part))
        changed = {l for l in T.n if T.n.get(l) != before.get(l)}
        self.ctrl_bad += any(6 - T.n[l] < 0 for l in changed)
        for p in Pv:
            s = self.perm_of.get(T.idx[p])
            if s: s.discard(z)
        aff = set(self.watch.get(('c', z), ()))
        for l in changed: aff |= self.watch.get(('l',) + l, set())
        for key in T.cells_of[T.idx[z]]:
            for s in T.cells[key][:2]:
                if s not in T.idx: self.register(s)
        for y in aff:
            if y not in T.idx: self.update(y)
        return P, part

def run_mur(n, s0, S, depart, ordre='hasard'):
    for seed in range(s0, s0 + n):
        rng = random.Random(70000 + seed); t0 = time.time()
        dep = START6 if depart == 'six' else [(e, 0) for e in E]; base = 3 if depart == 'six' else 0
        M = Mur(dep); T = M.T; N0 = len(T.L); suite = []; nais_l = []; emp_l = []; ages = Counter(); lnh = []; gel = None; chain_ok = 0; chain_bad = 0; comp_of = {}
        for s in range(1, S + 1):
            mothers = list(range(len(T.L))); rng.shuffle(mothers); nais = 0; emp = 0; new = []
            if ordre == 'anciens': mothers.sort()
            elif ordre == 'jeunes': mothers.sort(reverse=True)
            for m in mothers:
                c = sorted(M.perm_of.get(m, ()))
                if not c: emp += 1; continue
                z = rng.choice(c); P, part = M.born(z, base + s); nais += 1; ages[s - max(0, T.step[m] - base)] += 1; new.append(z)
                i = T.idx[z]; cs = {comp_of[p] for p in P if p in comp_of}            # brins : composantes hors du depart
                if not cs: comp_of[i] = i
                else:
                    root = min(cs); comp_of[i] = root
                    if len(cs) > 1:
                        for j in list(comp_of):
                            if comp_of[j] in cs: comp_of[j] = root
                if s > 3:                                                                # le brin est-il une chaine ou chacun a pour parents les quatre derniers ?
                    same = sorted(j for j in comp_of if comp_of[j] == comp_of[i] and j != i)[-4:]
                    if sorted(P) == same: chain_ok += 1
                    else: chain_bad += 1
            suite.append(len(T.L)); nais_l.append(nais); emp_l.append(emp)
            if new: lnh.append(sum(math.log(sum(z)) for z in new) / len(new))
            if nais == 0: gel = s; break
        e = T.etat(base + len(suite)); sp = {int(k): v for k, v in e['spectre'].items()}
        ring_places = Counter()                                                          # places dont les parents sont nes et qui fermeraient un anneau : permises ?
        for z, (Pv, V, now) in M.info.items():
            if z in T.idx or not all(p in T.idx for p in Pv): continue
            k = sum(1 for v, p in V if v in T.idx); ring_places[(k, now)] += 1
        per_strand = Counter()
        for i in range(N0, len(T.L)):
            if T.step[i] - base > len(suite) - 20 and i in comp_of: per_strand[(comp_of[i], T.step[i])] += 1
        comps = Counter(comp_of.values()); sizes = sorted(comps.values(), reverse=True)
        k10 = min(10, len(suite)); xs = list(range(len(suite) - k10 + 1, len(suite) + 1))
        def fit(x, y):
            mx = sum(x) / len(x); my = sum(y) / len(y); sxx = sum((a - mx) ** 2 for a in x); sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); return sxy / sxx
        res = dict(partie='mur', depart=depart, graine=70000 + seed, balayages=len(suite), gel_au_balayage=gel, N_final=len(T.L), suite_N=suite, naissances=nais_l,
                   part_empeches_5_derniers=round(sum(emp_l[-5:]) / (sum(emp_l[-5:]) + sum(nais_l[-5:])), 4), anneaux=dict(sorted(T.kc.items())), F_fin=e['F_brut'], F_par_naissances=T.Fsum,
                   spectre=e['spectre'], part_charge_nulle=round(sp.get(0, 0) / e['liens'], 4), somme12_defauts=e['sommes_differentes_de_12'], liens_ok=(e['liens'] == 4 * len(T.L) - 10 + T.Fsum),
                   controles_en_defaut=M.ctrl_bad, exceptions_b=T.bexc, age_des_meres={str(a): v for a, v in sorted(ages.items())[:8]}, brins=sizes[:5],
                   chaine_parents_quatre_derniers=[chain_ok, chain_bad], ordre=ordre,
                   places_pretes_par_anneaux_et_permission={'%d_%s' % k: v for k, v in sorted(ring_places.items())},
                   naissances_par_brin_et_par_balayage_20_derniers=dict(sorted(Counter(per_strand.values()).items())), duree_s=round(time.time() - t0, 1))
        if gel is None and len(suite) >= 20:
            res['pente_N_derniers'] = round(fit(xs, suite[-k10:]), 3); res['exposant_10_derniers'] = round(fit([math.log(x) for x in xs], [math.log(v) for v in suite[-k10:]]), 3)
            res['facteur_10_derniers'] = round(math.exp(fit(xs, [math.log(v) for v in suite[-k10:]])), 4)
            res['chiffres_par_balayage'] = round(fit(list(range(10, len(lnh) + 1)), lnh[9:]) / math.log(10), 4)
            res['moyenne_ln_h_par_balayage'] = [round(v, 3) for v in lnh]
        out(res)

def run_bilanmur(files):
    Rr = [json.loads(l) for f in files for l in open(f) if l.strip()]; Rr = [r for r in Rr if r.get('partie') == 'mur']
    for dep, od in sorted({(r['depart'], r.get('ordre', 'hasard')) for r in Rr}):
        for S in sorted({r['balayages'] for r in Rr if r['depart'] == dep and r.get('ordre', 'hasard') == od and r['gel_au_balayage'] is None}):
            V = [r for r in Rr if r['depart'] == dep and r.get('ordre', 'hasard') == od and r['balayages'] == S and r['gel_au_balayage'] is None]
            pl = lambda k: [min(r[k] for r in V), max(r[k] for r in V)]
            ages = Counter()
            for r in V:
                for a, v in r['age_des_meres'].items(): ages[int(a)] += v
            pp = Counter(); rp = Counter()
            for r in V:
                for k, v in r['naissances_par_brin_et_par_balayage_20_derniers'].items(): pp[int(k)] += v
                for k, v in r['places_pretes_par_anneaux_et_permission'].items(): rp[k] += v
            out(dict(partie='bilanmur', depart=dep, ordre=od, balayages=S, naissances_par_brin_par_balayage=dict(sorted(pp.items())), places_pretes=dict(sorted(rp.items())), survivants=len(V), N_final=pl('N_final'), pente_N=pl('pente_N_derniers'), exposant=pl('exposant_10_derniers'), facteur=pl('facteur_10_derniers'),
                     empeches=pl('part_empeches_5_derniers'), charge_nulle=pl('part_charge_nulle'), anneaux=sorted({json.dumps(r['anneaux']) for r in V}), chiffres_par_balayage=pl('chiffres_par_balayage'),
                     brins=[r['brins'] for r in V], chaine=[sum(r['chaine_parents_quatre_derniers'][0] for r in V), sum(r['chaine_parents_quatre_derniers'][1] for r in V)],
                     controles_en_defaut=sum(r['controles_en_defaut'] for r in V), exceptions_b=sum(r['exceptions_b'] for r in V), age_des_meres=dict(sorted(ages.items())),
                     spectres_extremes=[min(min(int(c) for c in r['spectre']) for r in V), max(max(int(c) for c in r['spectre']) for r in V)]))
        G = [r for r in Rr if r['depart'] == dep and r.get('ordre', 'hasard') == od and r['gel_au_balayage'] is not None]
        out(dict(partie='bilanmur_gels', depart=dep, ordre=od, tirages=len([r for r in Rr if r['depart'] == dep and r.get('ordre', 'hasard') == od]), gels=sorted(Counter((r['N_final'], r['gel_au_balayage']) for r in G).items())))

# ------------------------------------------------------------------------------------------------ J : T44
def filles(T, c, born):
    """Places donnees a c par la tuile T : retourner un membre m != c ; garder si la tuile obtenue est la tuile-porte de la nouvelle."""
    res = []
    for m in sorted(T):
        if m == c: continue
        z = other(T, m)
        if z in born: continue
        Tz = flip(T, m)
        if porte(Tz, z) == Tz: res.append((z, Tz))
    return res

def dist_from(T, base):
    """Distance de la tuile T a la tuile base : nombre de retournements qui font baisser la hauteur vue de base."""
    S = tot(base); n = 0; T = set(T)
    hb = lambda x: -pr(x, S) // 3
    while frozenset(T) != base:
        s = tot(T); mv = None
        for v in sorted(T):
            o = tuple(a - 2 * b for a, b in zip(s, v))
            if hb(o) < hb(v): mv = v; break
        assert mv is not None
        T = set(flip(frozenset(T), mv)); n += 1
    return n

def matching(moms, adj, rng):
    moms = list(moms); rng.shuffle(moms); own = {}
    def tryit(m, seen):
        for z in rng.sample(adj[m], len(adj[m])):
            if z in seen: continue
            seen.add(z)
            if z not in own or tryit(own[z], seen): own[z] = m; return True
        return False
    for m in moms: tryit(m, set())
    return {m: z for z, m in own.items()}

def run_T44(n, G, s0):
    sys.setrecursionlimit(100000); Rb = flip(R, E[0]); tot_ok = 0; tot_bad = 0; uniq_bad = 0; places = {}; conflicts = 0; blocks = 0; per = []
    for seed in range(s0, s0 + n):
        rng = random.Random(4400 + seed); born = {E[1]: 0, E[2]: 1, E[3]: 2, E[4]: 2}; tile = {e: R for e in E}
        a = E[0]; b = other(R, E[0]); ma, mb = rng.sample(E[1:], 2); born[a] = 3; born[b] = 3; tile[b] = Rb; last = {ma: a, mb: b}; blocked = None
        for g in range(4, G + 1):
            cand = {}
            for c in list(born):
                if c in last:
                    l = last[c]; cand[c] = [(z, Tz) for z, Tz in filles(tile[l], l, born) if c in Tz]
                else: cand[c] = filles(tile[c], c, born)
            choice = {}
            if g == 4:
                adj = {c: [z for z, _ in cand[c]] for c in cand}; mt = matching(cand, adj, rng)
                for c, z in mt.items(): choice[c] = next(t for t in cand[c] if t[0] == z)
            else:
                taken = set(); order = sorted(cand); rng.shuffle(order)
                for c in order:
                    lib = [t for t in cand[c] if t[0] not in taken]
                    if lib: t = rng.choice(lib); choice[c] = t; taken.add(t[0])
            if len(choice) < len(cand): blocked = g; break
            for c, (z, Tz) in choice.items(): tile[z] = Tz; last[c] = z; born[z] = g
        ok = 0; bad = 0
        for z, g in born.items():
            if g < 3: continue
            Tz = porte(tile[z], z) if z not in R else R
            d = min(dist_from(Tz, R), dist_from(Tz, Rb)); ok += (d == g - 3); bad += (d != g - 3)
            # unicite du plus court chemin depuis R : chaque tuile du chemin de descente n'a qu'une descente
            U = Tz
            while U != R:
                ds = [v for v in U if is_descent(U, v)]
                if len(ds) != 1: uniq_bad += 1; break
                U = flip(U, ds[0])
            if z in places and places[z] != g: conflicts += 1
            places.setdefault(z, g)
        tot_ok += ok; tot_bad += bad; blocks += blocked is not None; per.append(dict(graine=4400 + seed, constituants=len(born), blocage=blocked))
    out(dict(partie='T44', tirages=n, generations=G, constituants_controles=tot_ok + tot_bad, egalite_g_moins_3=tot_ok, exceptions=tot_bad, plus_court_chemin_non_unique=uniq_bad,
             places_distinctes=len(places), places_vues_a_deux_generations=conflicts, blocages=blocks, detail=per))

# ------------------------------------------------------------------------------------------------ F : barreaux
def run_barreaux():
    lP = 1.616255e-35; anchors = [4.33e-35, 1.616e-35, lP / 1.947]; th = math.atan(math.sqrt(15) / 3); k = th * 3 / math.sqrt(15); rows = []
    for name, Lm in (('zepto', 1e-21), ('atto', 1e-18), ('femto', 1e-15), ('angstrom', 1e-10)):
        a = []; b = []; c = []
        for gr in anchors:
            Rr = Lm / gr; lnh = math.log(Rr / k)
            a.append(13 + (lnh - 6.2779) / 0.5571); b.append(6 + (lnh - 4.0474) / 0.5944); c.append(2 + math.log2(Rr ** 3 / 3))
        rows.append(dict(longueur=name, T35=[round(min(a), 2), round(max(a), 2)], toutes=[round(min(b), 2), round(max(b), 2)], compact=[round(min(c), 2), round(max(c), 2)],
                         T35_arrondi=[round(min(a)), round(max(a))], toutes_arrondi=[round(min(b)), round(max(b))], compact_arrondi=[round(min(c)), round(max(c))],
                         T35_plafond=[math.ceil(min(a)), math.ceil(max(a))], toutes_plafond=[math.ceil(min(b)), math.ceil(max(b))], compact_plafond=[math.ceil(min(c)), math.ceil(max(c))]))
    out(dict(partie='barreaux', coefficient=round(k, 5), rayon_degres=round(math.degrees(th), 3), rayon_h3_degres=round(math.degrees(math.atan(math.sqrt(15) / 9)), 3), lignes=rows,
             pente_toutes_les_cellules_depuis_q4q9=round((4.0474 - 2.2641) / 3, 4), dix_puissance_070_074=[round(10 ** 0.70, 3), round(10 ** 0.74, 3)], dix_puissance_07007_07357=[round(10 ** 0.7007, 3), round(10 ** 0.7357, 3)]))

def t35_history(seed, G):
    """La regle de T35 (relue dans x38_chaine.py / x40_etages.py, recodee) : liste de (constituant, generation), dans l'ordre des naissances."""
    rng = random.Random(seed); Rb = flip(R, E[0]); born = {E[1]: 0, E[2]: 1, E[3]: 2, E[4]: 2}; order = [(E[1], 0), (E[2], 1), (E[3], 2), (E[4], 2)]; tile = {e: R for e in E}
    a = E[0]; b = other(R, E[0]); ma, mb = rng.sample(E[1:], 2); born[a] = 3; born[b] = 3; order += [(a, 3), (b, 3)]; tile[b] = Rb; last = {ma: a, mb: b}
    for g in range(4, G + 1):
        cand = {}
        for c in list(born):
            if c in last: l = last[c]; cand[c] = [(z, Tz) for z, Tz in filles(tile[l], l, born) if c in Tz]
            else: cand[c] = filles(tile[c], c, born)
        choice = {}
        if g == 4:
            adj = {c: [z for z, _ in cand[c]] for c in cand}; mt = matching(cand, adj, rng)
            for c, z in mt.items(): choice[c] = next(t for t in cand[c] if t[0] == z)
        else:
            taken = set(); od = sorted(cand); rng.shuffle(od)
            for c in od:
                lib = [t for t in cand[c] if t[0] not in taken]
                if lib: t = rng.choice(lib); choice[c] = t; taken.add(t[0])
        if len(choice) < len(cand): return order, g
        for c, (z, Tz) in choice.items(): tile[z] = Tz; last[c] = z; born[z] = g
        order += [(z, g) for c, (z, Tz) in sorted(choice.items())]
    return order, None

def run_T35c(n, G, s0):
    """Charges sous la regle de T35, avec mon moteur : spectre par generation, charge selon l'age, tuiles fermees."""
    sys.setrecursionlimit(100000)
    for seed in range(s0, s0 + n):
        t0 = time.time(); order, blk = t35_history(4400 + seed, G); Ti = Tissu(cap=8192); rows = []; g0 = 0; ln = []
        for x, g in order:
            if g != g0 and g0 >= 3:
                Ti.close_tiles(g0); e = Ti.etat(g0); sp = {int(k): v for k, v in e['spectre'].items()}; L = e['liens']
                rows.append(dict(g=g0, N=e['N'], ok=(e['liens'] == e['quatreN_moins_10_plus_F'] and e['surface'] == e['troisN_moins_10_plus_F'] and e['sommes_differentes_de_12'] == 0 and e['F_brut'] == e['F_par_les_naissances']),
                                 pos=round(sum(v for c, v in sp.items() if c > 0) / L, 4), nul=round(sp.get(0, 0) / L, 4), neg=round(sum(v for c, v in sp.items() if c < 0) / L, 4),
                                 moy=round(sum(c * v for c, v in sp.items()) / L, 4), mini=min(sp), maxi=max(sp), fermees=Ti.tiles_closed, nees=Ti.tiles_born))
            g0 = g; Ti.nait(x, g)
        Ti.close_tiles(g0); e = Ti.etat(g0); sp = {int(k): v for k, v in e['spectre'].items()}; L = e['liens']
        rows.append(dict(g=g0, N=e['N'], ok=(e['liens'] == e['quatreN_moins_10_plus_F'] and e['surface'] == e['troisN_moins_10_plus_F'] and e['sommes_differentes_de_12'] == 0 and e['F_brut'] == e['F_par_les_naissances']),
                         pos=round(sum(v for c, v in sp.items() if c > 0) / L, 4), nul=round(sp.get(0, 0) / L, 4), neg=round(sum(v for c, v in sp.items() if c < 0) / L, 4),
                         moy=round(sum(c * v for c, v in sp.items()) / L, 4), mini=min(sp), maxi=max(sp), fermees=Ti.tiles_closed, nees=Ti.tiles_born))
        ages = {}
        for a_ in range(len(Ti.L)):
            for b_ in Ti.nbr[a_]:
                if a_ < b_: ages.setdefault(g0 - max(Ti.step[a_], Ti.step[b_]), []).append(Ti.charge(a_, b_))
        out(dict(partie='T35c', graine=4400 + seed, blocage=blk, generations=rows, controlees_b=Ti.bchk, exceptions_b=Ti.bexc, anneaux=dict(sorted(Ti.kc.items())),
                 age=[dict(age=k, liens=len(v), moyenne=round(sum(v) / len(v), 3), part_neg_ou_nulle=round(sum(1 for c in v if c <= 0) / len(v), 4)) for k, v in sorted(ages.items())],
                 moyenne_ln_h_derniere=round(sum(math.log(sum(x)) for x, g in order if g == g0) / sum(1 for x, g in order if g == g0), 4), duree_s=round(time.time() - t0, 1)))

def run_barreaux_mur(files):
    """Quatrieme colonne de la section 422, refaite sur mes tirages : premier balayage ou exp(moyenne de ln h des nouvelles-nees) x 0,7062 atteint longueur / grain."""
    Rr = [json.loads(l) for f in files for l in open(f) if l.strip()]; V = [r for r in Rr if r.get('partie') == 'mur' and r['gel_au_balayage'] is None and 'moyenne_ln_h_par_balayage' in r]
    lP = 1.616255e-35; anchors = [4.33e-35, 1.616e-35, lP / 1.947]; k = math.atan(math.sqrt(15) / 3) * 3 / math.sqrt(15); rows = []
    for name, Lm in (('zepto', 1e-21), ('atto', 1e-18), ('femto', 1e-15), ('angstrom', 1e-10)):
        bal = []; cons = []
        for r in V:
            for gr in anchors:
                tgt = math.log(Lm / gr / k); s_ = next((i + 1 for i, v in enumerate(r['moyenne_ln_h_par_balayage']) if v >= tgt), None)
                if s_ is not None: bal.append(s_); cons.append(r['suite_N'][s_ - 1])
        rows.append(dict(longueur=name, premier_balayage=[min(bal), max(bal)], constituants=[min(cons), max(cons)], lectures=len(bal)))
    out(dict(partie='barreaux_mur', survivants=len(V), lignes=rows))

if __name__ == '__main__':
    a = sys.argv[1:]; p = a[0]
    if p == 'paliers': run_paliers(int(a[1]))
    elif p == 'hasard': run_hasard(a[1], int(a[2]), int(a[3]), int(a[4]))
    elif p == 'construit': run_construit()
    elif p == 'S3': run_S3(int(a[1]))
    elif p == 'T46': run_T46()
    elif p == 'mur': run_mur(int(a[1]), int(a[2]), int(a[3]), a[4] if len(a) > 4 else 'six', a[5] if len(a) > 5 else 'hasard')
    elif p == 'bilanmur': run_bilanmur(a[1:])
    elif p == 'T44': run_T44(int(a[1]), int(a[2]), int(a[3]))
    elif p == 'barreaux': run_barreaux()
    elif p == 'T35c': run_T35c(int(a[1]), int(a[2]), int(a[3]))
    elif p == 'barreaux_mur': run_barreaux_mur(a[1:])
