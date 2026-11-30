#!/usr/bin/env python3
"""X-38, LA CHAINE DEPUIS LE POINT : premiere fermeture, rang, tissu acheve, temps.
Prediction scellee : x38_la_chaine_depuis_le_point_prediction.txt (SHA-256 dcb89573...cfffc6ff7), poussee avant ce calcul (commit 64c28e9).
Programme autonome : il n'importe aucun outil du laboratoire. Arithmetique exacte (entiers de Python, fractions) ; numpy ne sert qu'a
des produits d'entiers bornes (bornes controlees par des assertions).
 P1            : mitose a heritage complet ; signatures.
 P2            : places offertes aux quatre porteurs du premier tetraedre, rangs 2 a 8.
 P3a n g [s0]  : rang 3 depuis un constituant, regle de T28 adaptee, n tirages, g generations (graines s0, s0+1, ...).
 P3b n g [s0]  : rang 3 depuis un constituant, appariement maximal quelconque, n tirages, g generations.
 P4 n g [s0]   : rang 2 depuis un constituant, appariement maximal, n tirages, g generations.
 P5            : chaine autour de r constituants tous lies, rangs 3 a 12.
 P6 n          : homogeneite, n tuiles tirees.
 P7P9          : paliers 0 a 4 : groupes de quatre et de cinq tous lies (P7) ; anneaux (P9).
 P8P10 n       : regle a la lettre jusqu'au palier n (6) : hauteur du parent a l'enfant (P8) ; cousins (P10, palier 5).
 P8m n         : P8 sur n tuiles tirees par des marches de 60 pas au plus.
 P11 d         : hauteurs par distance de la tuile-porte, jusqu'a d (10).
 P12P13 d      : (C1) et tuiles-portes par parcours en largeur jusqu'a d (7) ; produits de toutes les paires (P13).
 compte h      : AJOUT NON SCELLE. Tous les constituants de hauteur au plus h (301) ; leur nombre selon la hauteur.
Racine R : base e0..e4 ; produit <a,b> = 2 somme(a_i b_i) - somme(a) somme(b) ; hauteur h(x) = somme des coordonnees.
Claude, 30 novembre 2026."""
import itertools, json, math, random, sys, time
from fractions import Fraction
import numpy as np

def prod(a, b): return 2 * sum(x * y for x, y in zip(a, b)) - sum(a) * sum(b)
def base(n): return [tuple(1 if i == j else 0 for j in range(n)) for i in range(n)]
E = base(5); RAC = frozenset(E)
def somme(vs): return tuple(sum(c) for c in zip(*vs))
def autre(T, f):
    """Rang 3 : l'autre cote de la cellule T prive de f, soit la somme des quatre autres moins f."""
    s = somme(T); return tuple(si - 2 * fi for si, fi in zip(s, f))
def retourne(T, f): return (T - {f}) | {autre(T, f)}
def h(x): return sum(x)
def sortie(d): print(json.dumps(d, ensure_ascii=False), flush=True)

def det(M):
    """Determinant exact d'une matrice carree d'entiers ou de fractions (elimination sans division fausse)."""
    M = [list(map(Fraction, r)) for r in M]; n = len(M); d = Fraction(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fraction(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f:
                for c in range(i, n): M[r][c] -= f * M[i][c]
    return d

def orthogonal(C):
    """Vecteur entier orthogonal, pour le produit, aux k vecteurs de C (k = dimension - 1) : cofacteurs des lignes G c."""
    n = len(C[0]); M = [[2 * c[j] - sum(c) for j in range(n)] for c in C]
    v = [(-1) ** k * det([[row[j] for j in range(n) if j != k] for row in M]) for k in range(n)]
    assert all(x.denominator == 1 for x in v); return tuple(int(x) for x in v)

def cotes3(C):
    """Rang 3 : les deux constituants lies aux quatre de la cellule C (exacts). Leve une erreur s'ils ne sont pas entiers."""
    C = list(C); n = orthogonal(C); q = prod(n, n); assert q > 0 and q % 12 == 0, ('cellule sans cotes entiers', C)
    k = math.isqrt(q // 12); assert 12 * k * k == q and all(x % k == 0 for x in n), ('cotes irrationnels', C)
    n0 = tuple(x // k for x in n); s = somme(C); v1 = tuple(a + b for a, b in zip(s, n0)); v2 = tuple(a - b for a, b in zip(s, n0))
    assert all(x % 2 == 0 for x in v1 + v2); return tuple(x // 2 for x in v1), tuple(x // 2 for x in v2)

def cotes2(C):
    """Rang 2 : les deux cercles lies aux trois du groupe C."""
    C = list(C); n = orthogonal(C); q = prod(n, n); assert q > 0 and q % 4 == 0
    k = math.isqrt(q // 4); assert 4 * k * k == q and all(x % k == 0 for x in n)
    n0 = tuple(x // k for x in n); s = somme(C); return tuple(a + b for a, b in zip(s, n0)), tuple(a - b for a, b in zip(s, n0))

def porte(T, u):
    """Tuile-porte de u par descente : on retourne tout membre autre que u dont l'autre cote est plus bas."""
    T = frozenset(T)
    while True:
        d = [v for v in T if v != u and h(autre(T, v)) < h(v)]
        if not d: return T
        T = retourne(T, min(d))

def descente(T):
    """Nombre de pas jusqu'a la racine en retournant un membre dont l'autre cote est plus bas ; None si l'on s'arrete ailleurs."""
    T = frozenset(T); n = 0
    while T != RAC:
        d = [v for v in T if h(autre(T, v)) < h(v)]
        if not d: return None
        T = retourne(T, min(d)); n += 1
    return n

class Tissu:
    """Constituants nes, voisins, cellules nees et places (cotes libres des cellules nees). rang 2 ou 3."""
    def __init__(self, rang=3, cap=8200):
        self.r = rang; self.n = rang + 2; self.L = []; self.idx = {}; self.M = np.zeros((cap, self.n), dtype=np.int64); self.S = np.zeros(cap, dtype=np.int64)
        self.vois = []; self.libres = {}; self.cellules = 0; self.suspectes = []; self.lieu = {}; self.gen = []
    def nait(self, x, g, lieu=None):
        i = len(self.L); assert x not in self.idx
        if i:
            assert int(np.abs(self.M[:i]).max()) * max(1, max(abs(c) for c in x)) < 2 ** 55
            p = 2 * self.M[:i] @ np.array(x, dtype=np.int64) - self.S[:i] * sum(x)
            assert int(p.max()) <= -1, ('CHEVAUCHEMENT', x, self.L[int(p.argmax())], int(p.max()))
            nb = [int(j) for j in np.nonzero(p == -1)[0]]
        else: nb = []
        self.L.append(x); self.idx[x] = i; self.M[i] = x; self.S[i] = sum(x); self.vois.append(set(nb)); self.gen.append(g); self.lieu[x] = lieu
        for j in nb: self.vois[j].add(i)
        self.libres.pop(x, None)
        k = self.r                                              # une cellule : x et k voisins tous lies
        for grp in itertools.combinations(nb, k):
            if all(b in self.vois[a] for a, b in itertools.combinations(grp, 2)):
                C = [self.L[a] for a in grp] + [x]; s1, s2 = cotes3(C) if self.r == 3 else cotes2(C); self.cellules += 1
                if s1 not in self.idx and s2 not in self.idx: self.suspectes.append((frozenset(C), s1, s2))
                for s in (s1, s2):
                    if s not in self.idx: self.libres.setdefault(s, set()).update(grp + (i,))
        return nb
    def sans_cote(self):
        """Cellules nees dont aucun cote n'est ne, a l'instant de l'appel."""
        out = [c for c in self.suspectes if c[1] not in self.idx and c[2] not in self.idx]; self.suspectes = out; return out
    def chevauchements(self):
        N = len(self.L); G = 2 * self.M[:N] @ self.M[:N].T - np.outer(self.S[:N], self.S[:N]); np.fill_diagonal(G, -9); return int((G > -1).sum()) // 2, int((G == -1).sum()) // 2

def couplage(meres, adj, rng):
    """Appariement maximal (chemins augmentants) entre meres et places ; ordre et listes melanges par rng."""
    meres = list(meres); rng.shuffle(meres); de_place = {}; de_mere = {}
    A = {m: rng.sample(sorted(adj[m]), len(adj[m])) for m in meres}
    def essaie(m, vu):
        for z in A[m]:
            if z in vu: continue
            vu.add(z)
            if z not in de_place or essaie(de_place[z], vu): de_place[z] = m; de_mere[m] = z; return True
        return False
    sys.setrecursionlimit(100000)
    for m in meres: essaie(m, set())
    return de_mere

# ---------------------------------------------------------------------------------------------------------------- P1
def partie_P1():
    V = [0]; A = set(); r = []
    for g in range(6):
        n = len(V); complet = (len(A) == n * (n - 1) // 2); r.append(dict(generation=g, sommets=n, liens=len(A), complet=complet, contient_un_cycle=(len(A) >= n and n > 0)))
        V2 = [2 * v for v in V] + [2 * v + 1 for v in V]; A2 = {(2 * v, 2 * v + 1) for v in V}
        for (u, v) in A:
            for a in (2 * u, 2 * u + 1):
                for b in (2 * v, 2 * v + 1): A2.add((min(a, b), max(a, b)))
        V, A = V2, A2
    sig = []
    for k in range(2, 9):
        G = 2 * np.eye(k) - np.ones((k, k)); ev = np.linalg.eigvalsh(G); sig.append(dict(k=k, positives=int((ev > 1e-9).sum()), negatives=int((ev < -1e-9).sum()), nulles=int((abs(ev) <= 1e-9).sum()),
                                                                                    valeurs_exactes='2 (k-1 fois) et 2-k'))
    sortie(dict(clause='P1', generations=r, premier_cycle=next(x['generation'] for x in r if x['contient_un_cycle']), signatures=sig))

# ---------------------------------------------------------------------------------------------------------------- P2
def noyau(M):
    """Base (fractions) du noyau d'une matrice (liste de lignes)."""
    M = [list(map(Fraction, r)) for r in M]; nc = len(M[0]); piv = []; r = 0
    for c in range(nc):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    libres = [c for c in range(nc) if c not in piv]; B = []
    for l in libres:
        v = [Fraction(0)] * nc; v[l] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -M[i][l]
        B.append(v)
    return B

def partie_P2():
    out = []
    for r in range(2, 9):
        n = r + 2; B = base(n); K4 = B[:4]
        v = [Fraction(sum(c), 2) for c in zip(*K4)]                                  # <v, e_j> = -1 pour les quatre
        assert all(prod(v, e) == -1 for e in K4)
        N = noyau([[2 * e[j] - sum(e) for j in range(n)] for e in K4]); dim = len(N)   # orthogonal aux quatre
        reste = 1 - prod(v, v)                                                        # <y, y> doit valoir ce reste
        if dim == 0: nb = 0; sol = []
        else:
            Gn = [[prod(a, b) for b in N] for a in N]
            mineurs = [det([row[:k] for row in Gn[:k]]) for k in range(1, dim + 1)]; assert all(m > 0 for m in mineurs), 'complement non defini positif'
            if dim == 1:
                t2 = reste / Gn[0][0]; t = Fraction(math.isqrt(t2.numerator), math.isqrt(t2.denominator)); assert t * t == t2
                sol = [tuple(a + s * t * b for a, b in zip(v, N[0])) for s in (1, -1)]; nb = 2
                assert all(prod(x, x) == 1 and all(prod(x, e) == -1 for e in K4) for x in sol)
            else: nb = 'infini'; sol = []
        d = dict(rang=r, dimension_du_complement=dim, carre_requis=str(reste), nombre_de_constituants_lies_aux_quatre=nb, dimension_de_la_famille=(dim - 1 if dim >= 1 else None),
                 solutions=[[str(c) for c in x] for x in sol])
        if r == 2:
            pl = []
            for i in range(4):
                tri = [B[j] for j in range(4) if j != i]; s1, s2 = cotes2(tri); assert B[i] in (s1, s2); pl.append(s2 if s1 == B[i] else s1)
            assert len(set(pl)) == 4
            d.update(places=4, appariements_complets=sum(1 for p in itertools.permutations(range(4)) if all(p[j] != j for j in range(4))))
        if r == 3:
            adj = {m: {0, 1} for m in range(4)}; d.update(places=2, meres=4, appariement_maximal=len(couplage(range(4), adj, random.Random(0))))
        out.append(d)
    sortie(dict(clause='P2', rangs=out))

# ---------------------------------------------------------------------------------------------------------------- P3
def depart3():
    """Generations 0, 1, 2 au rang 3 : p = e1 ; q = e2 ; les deux filles e3, e4 (quatre tous lies). Les deux cotes : e0 et b."""
    Ti = Tissu(3, cap=3200); Ti.nait(E[1], 0); Ti.nait(E[2], 1, lieu=('heritage', E[1])); Ti.nait(E[3], 2, lieu=('heritage', E[1])); Ti.nait(E[4], 2, lieu=('heritage', E[2]))
    return Ti

def filles_propres(T, c, nes):
    """Cotes au-dela des cellules de T contenant c dont la tuile retournee est la tuile-porte : (fille, membre laisse de cote, tuile)."""
    out = []
    for m in sorted(T):
        if m == c: continue
        z = autre(T, m)
        if z in nes: continue
        Tz = retourne(T, m)
        if porte(Tz, z) == Tz: out.append((z, m, Tz))
    return out

def partie_P3a(n, G, s0):
    attendu = [1, 2, 4, 6] + [3 * 2 ** (g - 2) for g in range(4, G + 1)]; bilan = dict(tirages=0, blocages=0, suites_exactes=0, cellules_sans_cote_hors_premier_tetraedre=0, chevauchements=0)
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Ti = depart3(); N = [1, 2, 4]; bloque = None
        assert len(Ti.sans_cote()) == 1                                           # le premier tetraedre, avant la generation 3
        a, b = E[0], autre(RAC, E[0]); assert set(Ti.libres) == {a, b}
        ma, mb = rng.sample(E[1:], 2)                                             # generation 3 : deux des quatre porteurs se divisent
        tuile = {e: RAC for e in E}; tuile[b] = retourne(RAC, a); derniere = {ma: a, mb: b}
        Ti.nait(a, 3, lieu=('cellule', ma)); Ti.nait(b, 3, lieu=('cellule', mb)); N.append(len(Ti.L)); sc = len(Ti.sans_cote())
        for g in range(4, G + 1):
            nes = Ti.idx; cand = {}
            for c in list(Ti.L):
                if c in derniere: l = derniere[c]; cand[c] = [(z, m, Tz) for (z, m, Tz) in filles_propres(tuile[l], l, nes) if m != c]
                else: cand[c] = filles_propres(tuile[c], c, nes)
            choix = {}
            if g == 4:                                                             # premieres filles des membres de la racine : un appariement (T28 demande des filles distinctes)
                adj = {c: {z for (z, m, Tz) in cand[c]} for c in cand}; ap = couplage(list(cand), adj, rng)
                for c, z in ap.items(): choix[c] = next(t for t in cand[c] if t[0] == z)
            else:                                                                  # ensuite : dans un ordre quelconque, chacun prend une fille possible encore libre
                pris = set(); ordre = list(cand); rng.shuffle(ordre)
                for c in ordre:
                    lib = [t for t in cand[c] if t[0] not in pris]
                    if lib: t = rng.choice(lib); choix[c] = t; pris.add(t[0])
            if len(choix) < len(cand): bloque = g; break
            for c, (z, m, Tz) in choix.items(): tuile[z] = Tz; derniere[c] = z
            for c, (z, m, Tz) in choix.items(): Ti.nait(z, g, lieu=('cellule', c))
            N.append(len(Ti.L)); sc += len(Ti.sans_cote())
        ch, liens = Ti.chevauchements() if len(Ti.L) <= 3200 else (None, None)
        r = dict(clause='P3a', graine=graine, N=N, exact=(N == attendu[:len(N)] and bloque is None), blocage_a_la_generation=bloque, cellules_nees=Ti.cellules,
                 cellules_sans_cote_ne_hors_premier_tetraedre=sc, paires_qui_se_chevauchent=ch, liens=liens, duree_s=round(time.time() - t0, 1))
        sortie(r); bilan['tirages'] += 1; bilan['blocages'] += bloque is not None; bilan['suites_exactes'] += r['exact']; bilan['cellules_sans_cote_hors_premier_tetraedre'] += sc; bilan['chevauchements'] += ch or 0
    sortie(dict(clause='P3a', bilan=True, generations=G, attendu=attendu, **bilan))

def partie_P3b(n, G, s0):
    attendu = [1, 2, 4, 6] + [3 * 2 ** (g - 2) for g in range(4, G + 1)]; bilan = dict(tirages=0, appariements_incomplets=0, suites_exactes=0, cellules_sans_cote_hors_premier_tetraedre=0, chevauchements=0, naissances_hors_plancher=0, naissances=0)
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Ti = depart3(); N = [1, 2, 4]; incomplets = []; sc = 0; hors = 0; nais = 0
        assert len(Ti.sans_cote()) == 1
        for g in range(3, G + 1):
            meres = list(range(len(Ti.L))); adj = {m: set() for m in meres}
            for z, ms in Ti.libres.items():
                for m in ms: adj[m].add(z)
            ap = couplage(meres, adj, rng)
            if len(ap) < len(meres) and g >= 4: incomplets.append((g, len(ap), len(meres)))
            nouv = [(Ti.L[m], z) for m, z in ap.items()]
            for mere, z in nouv:
                nb = Ti.nait(z, g, lieu=('cellule', mere)); nais += 1
                if g >= 4:                                                         # nee par sa tuile-porte ? (plancher fait de constituants deja nes, et contenant la mere)
                    C = None
                    for grp in itertools.combinations([Ti.L[j] for j in nb], 3 + 1):
                        if all(prod(x, y) == -1 for x, y in itertools.combinations(grp, 2)): C = frozenset(grp) | {z}; break
                    pl = porte(C, z) - {z}
                    if not all(f in Ti.idx and Ti.gen[Ti.idx[f]] < g for f in pl): hors += 1
            N.append(len(Ti.L)); sc += len(Ti.sans_cote())
        ch, liens = Ti.chevauchements()
        r = dict(clause='P3b', graine=graine, N=N, exact=(N == attendu[:len(N)]), appariements_incomplets=incomplets, cellules_sans_cote_ne_hors_premier_tetraedre=sc,
                 paires_qui_se_chevauchent=ch, liens=liens, naissances_hors_plancher=hors, duree_s=round(time.time() - t0, 1))
        sortie(r); bilan['tirages'] += 1; bilan['appariements_incomplets'] += len(incomplets); bilan['suites_exactes'] += r['exact']; bilan['cellules_sans_cote_hors_premier_tetraedre'] += sc
        bilan['chevauchements'] += ch; bilan['naissances_hors_plancher'] += hors; bilan['naissances'] += nais
    sortie(dict(clause='P3b', bilan=True, generations=G, attendu=attendu, **bilan))

# ---------------------------------------------------------------------------------------------------------------- P4
def partie_P4(n, G, s0):
    B = base(4); attendu = [2 ** g for g in range(G + 1)]; bilan = dict(tirages=0, suites_exactes=0, appariements_incomplets=0, naissances_a_plus_ou_moins_de_trois_voisins=0, paires_liees_non_parentes=0, chevauchements=0)
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Ti = Tissu(2, cap=2 ** G + 8); N = []
        Ti.nait(B[0], 0); N.append(1); Ti.nait(B[1], 1); N.append(2); Ti.nait(B[2], 2); Ti.nait(B[3], 2); N.append(4)   # (H1) : quatre cercles tous lies
        premiers = set(B); face = {}; incomplets = []; mauvais = 0
        for g in range(3, G + 1):
            meres = list(range(len(Ti.L))); adj = {m: set() for m in meres}
            for z, ms in Ti.libres.items():
                for m in ms: adj[m].add(z)
            ap = couplage(meres, adj, rng)
            if len(ap) < len(meres): incomplets.append((g, len(ap), len(meres)))
            nouv = list(ap.values()); debut = len(Ti.L)
            for z in nouv:
                nb = Ti.nait(z, g); face[z] = frozenset(Ti.L[j] for j in nb)
                if len(nb) != 3 or any(j >= debut for j in nb): mauvais += 1
            N.append(len(Ti.L))
        NN = len(Ti.L); non_par = 0; chev = 0
        for lo in range(0, NN, 1024):                                               # toutes les paires, par tranches
            Gm = 2 * Ti.M[lo:lo + 1024] @ Ti.M[:NN].T - np.outer(Ti.S[lo:lo + 1024], Ti.S[:NN])
            for i, j in zip(*np.nonzero(Gm >= -1)):
                i = int(i) + lo; j = int(j)
                if i >= j: continue
                if Gm[i - lo, j] > -1: chev += 1; continue
                x, y = Ti.L[i], Ti.L[j]                                              # y ne apres x
                if x in premiers and y in premiers: continue
                if x not in face.get(y, ()): non_par += 1
        r = dict(clause='P4', graine=graine, N=N, exact=(N == attendu), appariements_incomplets=incomplets, naissances_a_plus_ou_moins_de_trois_voisins_nes=mauvais,
                 paires_liees_dont_aucun_n_est_ne_dans_un_groupe_contenant_l_autre=non_par, paires_qui_se_chevauchent=chev, duree_s=round(time.time() - t0, 1))
        sortie(r); bilan['tirages'] += 1; bilan['suites_exactes'] += r['exact']; bilan['appariements_incomplets'] += len(incomplets); bilan['naissances_a_plus_ou_moins_de_trois_voisins'] += mauvais
        bilan['paires_liees_non_parentes'] += non_par; bilan['chevauchements'] += chev
    sortie(dict(clause='P4', bilan=True, generations=G, **bilan))

# ---------------------------------------------------------------------------------------------------------------- P5
def partie_P5():
    out = []
    for r in range(3, 13):
        n = r + 2; B = [tuple(Fraction(c) for c in e) for e in base(n)]; tau = B[:r]; st = somme(tau); x = [B[r], B[r + 1]]; k = Fraction(2, r - 1); suite = []; premier = None
        for m in range(2, 9):
            nx = tuple(k * (s + a) - b for s, a, b in zip(st, x[-1], x[-2])); x.append(nx)
            assert prod(nx, nx) == 1 and all(prod(nx, t) == -1 for t in tau) and prod(nx, x[-2]) == -1
            p = prod(x[0], nx); suite.append(dict(pas=m, produit_avec_le_depart=str(p), egal_au_depart=(nx == x[0])))
            if premier is None and p > -1: premier = m
        out.append(dict(rang=r, premier_pas_ou_le_produit_depasse_moins_un=premier, produit_a_ce_pas=next(s['produit_avec_le_depart'] for s in suite if s['pas'] == premier),
                        retour_exact_au_depart=next((s['pas'] for s in suite if s['egal_au_depart']), None), produits=suite[:5]))
    sortie(dict(clause='P5', rangs=out))

# ---------------------------------------------------------------------------------------------------------------- P6
def boule(T0, d):
    vu = {T0: 0}; front = [T0]
    for k in range(1, d + 1):
        nv = []
        for T in front:
            for f in T:
                T2 = retourne(T, f)
                if T2 not in vu: vu[T2] = k; nv.append(T2)
        front = nv
    return vu

def partie_P6(n):
    t0 = time.time(); B0 = boule(RAC, 6); L0 = list(B0); consts0 = sorted({v for T in L0 for v in T}); h0 = sorted(h(v) for v in consts0)
    A0 = np.array([v for T in L0 for v in sorted(T)], dtype=np.int64)                # toutes les tuiles de la boule, a plat
    rng = random.Random(38); c = dict(tuiles_tirees=0, matrice_entiere=0, determinant_pm1=0, produit_conserve=0, boule_envoyee_sur_boule=0, memes_hauteurs_vues_de_la_tuile=0, plus_longue_marche=0, plus_grande_hauteur=0)
    for i in range(n):
        T = RAC; pas = rng.randint(1, 40)
        for _ in range(pas): T = retourne(T, rng.choice(sorted(T)))
        ordre = sorted(T); rng.shuffle(ordre); g = [list(v) for v in ordre]            # g envoie e_i sur ordre[i] : x -> somme x_i ordre[i]
        c['tuiles_tirees'] += 1; c['plus_longue_marche'] = max(c['plus_longue_marche'], pas); c['plus_grande_hauteur'] = max(c['plus_grande_hauteur'], max(h(v) for v in T))
        c['matrice_entiere'] += all(isinstance(x, int) for v in g for x in v); c['determinant_pm1'] += det(g) in (1, -1)
        c['produit_conserve'] += all(prod(ordre[a], ordre[b]) == (1 if a == b else -1) for a in range(5) for b in range(5))
        assert max(abs(x) for v in g for x in v) < 2 ** 45
        img = A0 @ np.array(g, dtype=np.int64); img = img.reshape(len(L0), 5, 5); image = {frozenset(tuple(int(x) for x in v) for v in til) for til in img}
        BT = boule(T, 6); c['boule_envoyee_sur_boule'] += (image == set(BT))
        sT = somme(T); hT = sorted(-prod(v, sT) // 3 for v in {v for Tu in BT for v in Tu}); c['memes_hauteurs_vues_de_la_tuile'] += (hT == h0)
    sortie(dict(clause='P6', tuiles_a_six_pas_au_plus_de_R=len(B0), constituants_dans_cette_boule=len(consts0), duree_s=round(time.time() - t0, 1), **c))

# ---------------------------------------------------------------------------------------------------------------- paliers (regle a la lettre)
def paliers(n):
    """Regle a la lettre : a chaque palier, tous les cotes libres des cellules nees naissent ensemble. Palier 0 : la racine."""
    Ti = Tissu(3, cap=40000 if n >= 6 else 2000); tailles = []
    for e in E: Ti.nait(e, 0)
    tailles.append(5)
    for p in range(1, n + 1):
        nouv = sorted(Ti.libres)
        for z in nouv: Ti.nait(z, p)
        tailles.append(len(nouv))
    return Ti, tailles

def partie_P7P9():
    t0 = time.time(); Ti, tailles = paliers(4); N = len(Ti.L); V = Ti.vois
    # P7 : groupes de quatre et de cinq tous lies
    tri = [(a, b, c) for a in range(N) for b in V[a] if b > a for c in (V[a] & V[b]) if c > b]
    quatre = [(a, b, c, d) for (a, b, c) in tri for d in (V[a] & V[b] & V[c]) if d > c]
    cinq = [(a, b, c, d, e) for (a, b, c, d) in quatre for e in (V[a] & V[b] & V[c] & V[d]) if e > d]
    q_ok = 0; q_bad = []
    for q in quatre:
        C = [Ti.L[i] for i in q]
        try: s1, s2 = cotes3(C); ok = descente(frozenset(C) | {s1}) is not None and descente(frozenset(C) | {s2}) is not None
        except AssertionError: ok = False
        q_ok += ok
        if not ok and len(q_bad) < 3: q_bad.append([list(v) for v in C])
    c_ok = sum(1 for q in cinq if descente(frozenset(Ti.L[i] for i in q)) is not None)
    sortie(dict(clause='P7', paliers=tailles, constituants=N, groupes_de_trois_tous_lies=len(tri), groupes_de_quatre_tous_lies=len(quatre), dont_cellules_d_une_tuile_de_A=q_ok, exemples_hors=q_bad,
                groupes_de_cinq_tous_lies=len(cinq), dont_tuiles_de_A=c_ok, duree_s=round(time.time() - t0, 1)))
    # P9 : anneaux
    t0 = time.time(); c = dict(groupes_de_trois=0, fermeture_au_septieme=0, six_distincts=0, sommes_opposees_egales_a_2s=0, ordre_bas_moyens_hauts=0, distances_d_d1_d2_d3_d2_d1=0,
                               tuile_la_plus_proche_est_la_plus_basse=0, a1_et_a2_plus_petits_que_s=0); ex = []
    for (a, b, cc) in tri:
        tau = [Ti.L[a], Ti.L[b], Ti.L[cc]]; st = somme(tau); s = h(st); w = Ti.L[min(V[a] & V[b] & V[cc])]; s1, s2 = cotes3(tau + [w]); x = [w, s1]
        for _ in range(7): x.append(tuple(p + q - r for p, q, r in zip(st, x[-1], x[-2])))
        c['groupes_de_trois'] += 1; c['fermeture_au_septieme'] += (x[6] == x[0] and x[7] == x[1]); six = x[:6]; c['six_distincts'] += (len(set(six)) == 6)
        al = [h(v) for v in six]; c['sommes_opposees_egales_a_2s'] += all(al[k] + al[k + 3] == 2 * s for k in range(3))
        dist = [descente(frozenset(tau) | {six[k], six[(k + 1) % 6]}) for k in range(6)]; k0 = min(range(6), key=lambda k: dist[k])
        c['distances_d_d1_d2_d3_d2_d1'] += ([dist[(k0 + j) % 6] - dist[k0] for j in range(6)] == [0, 1, 2, 3, 2, 1])
        kb = min(range(6), key=lambda k: al[k] + al[(k + 1) % 6]); c['tuile_la_plus_proche_est_la_plus_basse'] += (kb == k0)
        r = [al[(k0 + j) % 6] for j in range(6)]; bas = (r[0], r[1]); moy = (r[2], r[5]); haut = (r[3], r[4])
        ok = max(bas) < min(moy) and max(moy) < min(haut); c['ordre_bas_moyens_hauts'] += ok; c['a1_et_a2_plus_petits_que_s'] += (r[0] < s and r[1] < s)
        if not ok and len(ex) < 3: ex.append(dict(tau=[list(v) for v in tau], hauteurs=r, s=s))
    sortie(dict(clause='P9', exemples_hors_ordre=ex, duree_s=round(time.time() - t0, 1), **c))

def partie_P8P10(n):
    t0 = time.time(); Ti, tailles = paliers(n); N = len(Ti.L); c = dict(constituants_hors_racine=0, paires_parent_enfant=0, exceptions_h_x_plus_petit_que_h_f_plus_2=0, plus_petit_ecart=None,
                                                                    mur_du_plancher_ne_separe_pas=0, mur_oppose_a_un_parent_separe=0, plancher_non_ne_ou_ne_au_meme_palier=0); ecarts = {}
    pl = {}; premier = {}
    for i, x in enumerate(Ti.L):
        if x in RAC: continue
        nb = sorted(Ti.vois[i]); C = None
        for grp in itertools.combinations([j for j in nb if Ti.gen[j] < Ti.gen[i]], 4):
            if all(b in Ti.vois[a] for a, b in itertools.combinations(grp, 2)): C = frozenset(Ti.L[j] for j in grp) | {x}; break
        T = porte(C, x); F = T - {x}; pl[x] = F; a = autre(T, x); c['constituants_hors_racine'] += 1
        c['plancher_non_ne_ou_ne_au_meme_palier'] += (not all(f in Ti.idx and Ti.gen[Ti.idx[f]] < Ti.gen[i] for f in F))
        c['mur_du_plancher_ne_separe_pas'] += (not h(x) > h(a))
        for f in F:
            c['paires_parent_enfant'] += 1; e = h(x) - h(f); ecarts[e] = ecarts.get(e, 0) + 1
            c['exceptions_h_x_plus_petit_que_h_f_plus_2'] += (e < 2); c['mur_oppose_a_un_parent_separe'] += (not h(autre(T, f)) > h(f))
            s = sum(h(g) for g in F if g != f); assert h(x) == h(f) + s - h(a)
    c['plus_petit_ecart'] = min(ecarts); pe = sorted(ecarts.items())[:6]
    sortie(dict(clause='P8', palier=n, tailles_des_paliers=tailles, constituants=N, plus_petits_ecarts_et_leurs_effectifs=pe, plus_grande_hauteur=int(Ti.S[:N].max()), duree_s=round(time.time() - t0, 1), **c))
    # P10 : cousins du palier 5 (tissu des paliers 0 a 5)
    t0 = time.time(); N5 = sum(tailles[:6]); G = 2 * Ti.M[:N5] @ Ti.M[:N5].T - np.outer(Ti.S[:N5], Ti.S[:N5]); liees = 0; germe = 0; parent = 0; cousins = []
    for i, j in zip(*np.nonzero(np.triu(G == -1, 1))):
        x, y = Ti.L[int(i)], Ti.L[int(j)]; liees += 1
        if x in RAC and y in RAC: germe += 1
        elif (y not in RAC and x in pl[y]) or (x not in RAC and y in pl[x]): parent += 1
        else: cousins.append((x, y))
    eg = sum(1 for x, y in cousins if h(x) == h(y)); dv = {}
    for x, y in cousins: d = abs(h(x) - h(y)); dv[d] = dv.get(d, 0) + 1
    X = {}
    for v in range(5):
        Mv = autre(RAC, E[v]); Tm = retourne(RAC, E[v])
        for w in range(5):
            if w != v: X[(v, w)] = autre(Tm, E[w])
    dix = sum(1 for v in range(5) for w in range(v + 1, 5) if h(X[(v, w)]) == h(X[(w, v)]) and ((X[(v, w)], X[(w, v)]) in cousins or (X[(w, v)], X[(v, w)]) in cousins))
    sortie(dict(clause='P10', constituants_paliers_0_a_5=N5, paires_liees=liees, dans_la_racine=germe, parent_et_enfant=parent, cousins=len(cousins), cousins_de_meme_hauteur=eg, cousins_de_hauteurs_differentes=len(cousins) - eg,
                ecarts_de_hauteur_entre_cousins=sorted(dv.items()), les_dix_paires_X_vw_X_wv_cousines_et_de_meme_hauteur=dix, duree_s=round(time.time() - t0, 1)))

def partie_P8m(n):
    rng = random.Random(3838); c = dict(tuiles=0, constituants_controles=0, paires_parent_enfant=0, exceptions=0, plus_grande_hauteur_chiffres=0, plus_longue_distance=0); t0 = time.time()
    for i in range(n):
        T = RAC
        for _ in range(rng.randint(1, 60)): T = retourne(T, rng.choice(sorted(T)))
        c['tuiles'] += 1
        for x in T:
            if x in RAC: continue
            Tx = porte(T, x); F = Tx - {x}; a = autre(Tx, x); c['constituants_controles'] += 1
            for f in F: c['paires_parent_enfant'] += 1; c['exceptions'] += (not (h(x) >= h(f) + 2 and h(x) > h(a) and h(autre(Tx, f)) > h(f)))
            c['plus_grande_hauteur_chiffres'] = max(c['plus_grande_hauteur_chiffres'], len(str(h(x))))
        d = descente(T); c['plus_longue_distance'] = max(c['plus_longue_distance'], d if d is not None else -1); assert d is not None
    sortie(dict(clause='P8', marches=True, duree_s=round(time.time() - t0, 1), **c))

# ---------------------------------------------------------------------------------------------------------------- P11
def partie_P11(D):
    t0 = time.time(); V = list(E); ident = {v: i for i, v in enumerate(V)}; H = [1] * 5; niveau = {tuple(range(5))}; vus = set(range(5)); lignes = [dict(d=0, tuiles=1, nouveaux_constituants=5, H=1, m=1)]
    for d in range(1, D + 1):
        suivant = set(); nouv = []
        for T in niveau:
            hs = sum(H[i] for i in T); vec = [V[i] for i in T]; st = somme(vec)
            for i in T:
                if hs > 3 * H[i]:                                                 # l'autre cote est plus haut : on s'eloigne (C1)
                    z = tuple(a - 2 * b for a, b in zip(st, V[i])); j = ident.get(z)
                    if j is None: j = len(V); ident[z] = j; V.append(z); H.append(sum(z))
                    if j not in vus: vus.add(j); nouv.append(j)
                    suivant.add(tuple(sorted((set(T) - {i}) | {j})))
        niveau = suivant; hh = [H[j] for j in nouv]
        lignes.append(dict(d=d, tuiles=len(niveau), nouveaux_constituants=len(nouv), H=max(hh), m=min(hh), rapport_H=round(max(hh) / lignes[-1]['H'], 6), m_sur_d2=round(min(hh) / d ** 2, 4)))
    sortie(dict(clause='P11', raison_de_Coxeter=round((1 + math.sqrt(2) + math.sqrt(2 * math.sqrt(2) - 1)) / 2, 9), niveaux=lignes, duree_s=round(time.time() - t0, 1)))

# ---------------------------------------------------------------------------------------------------------------- P12, P13
def partie_P12P13(D):
    t0 = time.time(); vu = {tuple(E): 0}; front = [tuple(E)]; tous = {RAC: 0}; typ = {e: i for i, e in enumerate(E)}; incoh = 0
    for k in range(1, D + 1):
        nv = []
        for T in front:
            st = somme(T)
            for i in range(5):
                z = tuple(a - 2 * b for a, b in zip(st, T[i])); T2 = T[:i] + (z,) + T[i + 1:]; F2 = frozenset(T2)
                if typ.setdefault(z, i) != i: incoh += 1
                if F2 not in tous: tous[F2] = k; vu[T2] = k; nv.append(T2)
        front = nv
    c = dict(tuiles=len(tous), murs_controles=0, desaccords=0, egalites_de_hauteur=0, voisines_a_meme_distance=0)
    for T, d in tous.items():
        if d >= D: continue
        for f in T:
            T2 = retourne(T, f); d2 = tous[T2]; f2 = autre(T, f); c['murs_controles'] += 1
            c['egalites_de_hauteur'] += (h(f2) == h(f)); c['voisines_a_meme_distance'] += (d2 == d); c['desaccords'] += ((d2 < d) != (h(f2) < h(f)))
    proche = {}
    for T, d in tous.items():
        for v in T:
            if v not in proche or d < proche[v][0]: proche[v] = (d, [T])
            elif d == proche[v][0]: proche[v][1].append(T)
    cons = [v for v, (d, L) in proche.items() if d <= D - 1]; uniq = sum(1 for v in cons if len(proche[v][1]) == 1); acc = sum(1 for v in cons if porte(proche[v][1][0], v) == proche[v][1][0])
    dist_ok = sum(1 for T, d in tous.items() if descente(T) == d)
    sortie(dict(clause='P12', profondeur=D, tuiles_par_distance=[sum(1 for d in tous.values() if d == k) for k in range(D + 1)], constituants_dont_la_tuile_la_plus_proche_est_a_moins_de_D=len(cons),
                tuile_la_plus_proche_unique=uniq, egale_a_la_tuile_porte_par_descente=acc, tuiles_dont_la_descente_compte_la_distance=dist_ok, positions_incoherentes=incoh, duree_s=round(time.time() - t0, 1), **c))
    t0 = time.time(); L = sorted(cons); M = np.array(L, dtype=np.int64); s = M.sum(1); G = 2 * M @ M.T - np.outer(s, s); ty = np.array([typ[v] for v in L]); meme = ty[:, None] == ty[None, :]
    hors = ~np.eye(len(L), dtype=bool); c = dict(constituants=len(L), paires=int(hors.sum()) // 2, plus_grand_produit_entre_deux_distincts=int(G[hors].max()), paires_liees=int((G[hors] == -1).sum()) // 2,
                                                 positions_differentes_hors_forme=int((((-1 - G) % 6 != 0) & ~meme).sum()), meme_position_hors_forme=int((((1 - G) % 6 != 0) & meme & hors).sum()),
                                                 meme_position_et_produit_plus_grand_que_moins_5=int(((G > -5) & meme & hors).sum()), paires_liees_de_meme_position=int(((G == -1) & meme & hors).sum()) // 2)
    vals = sorted({int(x) for x in np.unique(G[hors])}, reverse=True)[:8]
    sortie(dict(clause='P13', plus_grands_produits=vals, constituants_par_position=[int((ty == i).sum()) for i in range(5)], duree_s=round(time.time() - t0, 1), **c))

# ---------------------------------------------------------------------------------------------------------------- ajout non scelle
def partie_compte(Hmax):
    """Tous les constituants de hauteur <= Hmax : tuiles dont tous les membres ont une hauteur <= Hmax, atteintes en s'eloignant de la racine.
    (Un constituant de hauteur <= Hmax a ses quatre parents plus bas que lui (T38) ; en redescendant de sa tuile-porte, les hauteurs ne montent jamais.)"""
    t0 = time.time(); V = list(E); ident = {v: i for i, v in enumerate(V)}; H = [1] * 5; T0 = tuple(range(5)); vues = {T0}; pile = [T0]
    while pile:
        T = pile.pop(); hs = sum(H[i] for i in T); st = somme([V[i] for i in T])
        for i in T:
            hz = hs - 2 * H[i]
            if hz > H[i] and hz <= Hmax:
                z = tuple(a - 2 * b for a, b in zip(st, V[i])); j = ident.get(z)
                if j is None: j = len(V); ident[z] = j; V.append(z); H.append(hz)
                T2 = tuple(sorted((set(T) - {i}) | {j}))
                if T2 not in vues: vues.add(T2); pile.append(T2)
    Hs = sorted(H); seuils = [9, 19, 37, 75, 151, 301]; seuils = [t for t in seuils if t <= Hmax]; import bisect
    comptes = [bisect.bisect_right(Hs, t) for t in seuils]
    pentes = [round(math.log(comptes[k + 1] / comptes[k]) / math.log(seuils[k + 1] / seuils[k]), 4) for k in range(len(seuils) - 1)]
    sortie(dict(ajout_non_scelle='compte', hauteur_maximale=Hmax, constituants=len(V), tuiles=len(vues), seuils=seuils, constituants_de_hauteur_au_plus_le_seuil=comptes,
                pentes_logarithmiques_entre_seuils_successifs=pentes, valeur_classique_de_la_dimension_du_residu=2.4739465, duree_s=round(time.time() - t0, 1)))

if __name__ == '__main__':
    a = sys.argv[1:]; p = a[0]
    if p == 'P1': partie_P1()
    elif p == 'P2': partie_P2()
    elif p == 'P3a': partie_P3a(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
    elif p == 'P3b': partie_P3b(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
    elif p == 'P4': partie_P4(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
    elif p == 'P5': partie_P5()
    elif p == 'P6': partie_P6(int(a[1]))
    elif p == 'P7P9': partie_P7P9()
    elif p == 'P8P10': partie_P8P10(int(a[1]))
    elif p == 'P8m': partie_P8m(int(a[1]))
    elif p == 'P11': partie_P11(int(a[1]))
    elif p == 'P12P13': partie_P12P13(int(a[1]))
    elif p == 'compte': partie_compte(int(a[1]))
