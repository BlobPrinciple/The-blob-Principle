#!/usr/bin/env python3
"""X-39, LES TROIS TEMPS : ce que la chaine depuis le point porte de chacun, et les deux horloges.
Prediction scellee : x39_les_trois_temps_prediction.txt (SHA-256 4d032f6a...38a92fd7), poussee avant ce calcul (commit 7f91131).
Importe x38_chaine.py, du meme dossier, et rien d'autre du laboratoire. Arithmetique exacte (entiers de Python, fractions) ; les
logarithmes de Q8 sont des flottants.
 Q1            : T42 (a) et (c) sur les 300 constituants dont la tuile-porte est a quatre pas au plus.
 Q3            : T43 (d) sur tous les couples parent-enfant a cinq pas au plus.
 Q4            : T43 (b) : palier de naissance et rho, regle ou toutes les cellules enfantent, paliers 1 a 5.
 Q5            : T43 (c) : les deux realisations pour 300 paires dont aucun n'est l'ancetre de l'autre.
 Q6            : part des paires dont l'ordre des hauteurs est renverse entre R et quatre tuiles.
 Q7Q8 n g [s0] : les deux horloges et les hauteurs sous la regle de T35, n tirages, g generations (graines s0, s0+1, ...).
 bilan f1 f2.. : bilan de Q7 et de Q8 sur les sorties de Q7Q8.
 Q9 n          : les deux horloges sous la regle ou toutes les cellules enfantent, jusqu'au palier n.
Racine R : base e0..e4 ; hauteur vue d'une tuile de somme S : -<x,S>/3.
Claude, 30 novembre 2026."""
import itertools, json, math, os, random, sys, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                   # lance avec python3 -I : le dossier du programme n'est pas cherche d'office
from x38_chaine import E, RAC, prod, somme, autre, retourne, h, sortie, porte, boule, Tissu, couplage, filles_propres

def hS(x, S):
    v = -prod(x, S); assert v % 3 == 0; return v // 3
def porte_S(T, u, S):
    """Tuile-porte de u comptee depuis la tuile de somme S, par descente a partir d'une tuile T qui contient u."""
    T = frozenset(T)
    while True:
        d = [v for v in T if v != u and hS(autre(T, v), S) < hS(v, S)]
        if not d: return T
        T = retourne(T, min(d))
def portes(D):
    """Pour tout constituant dont la tuile-porte est a D pas au plus de R : (tuile-porte, distance). Parcours en largeur."""
    vu = boule(RAC, D); g = {}
    for T, k in sorted(vu.items(), key=lambda t: t[1]):
        for x in T:
            if x not in g: g[x] = (T, k)
    return g, vu
def echange(Tc, x, y):
    """Application lineaire qui echange x et y et fixe les trois autres membres de la tuile Tc."""
    t = sorted(Tc); im = {x: y, y: x}; t2 = [im.get(u, u) for u in t]
    def f(v):
        p = [prod(v, u) for u in t]; s = sum(p); c = [Fraction(pi, 2) - Fraction(s, 6) for pi in p]      # coordonnees de v dans la base t
        w = [sum(ci * ui[k] for ci, ui in zip(c, t2)) for k in range(5)]
        assert all(z.denominator == 1 for z in w); return tuple(int(z) for z in w)
    return f

def partie_Q1():
    g, vu = portes(4); C = sorted(g); assert len(C) == 300; rng = random.Random(39); essais = ex = 0
    for _ in range(2000):                                                        # (i) T42 (c)
        x, y = rng.sample(C, 2)
        for a, b in ((x, y), (y, x)):
            T = g[a][0]
            if b in T: T = retourne(T, b)
            S = somme(T); essais += 1
            ex += not (a in T and b not in T and hS(a, S) == 1 and hS(b, S) >= 3)
    sortie(dict(clause='Q1 (i)', constituants=len(C), paires_tirees=2000, essais=essais, exceptions=ex))
    idx = {}                                                                      # (ii) T42 (a)
    for T in boule(RAC, 6):
        for x in T: idx.setdefault(x, []).append(T)
    liees = [(x, y) for x, y in itertools.combinations(C, 2) if prod(x, y) == -1]; sans_tuile = exl = 0
    for x, y in liees:
        Tc = next((T for T in idx[x] if y in T), None)
        if Tc is None: sans_tuile += 1; continue
        f = echange(Tc, x, y); im = [f(e) for e in E]
        ok = f(x) == y and f(y) == x and all(prod(im[i], im[j]) == prod(E[i], E[j]) for i in range(5) for j in range(5))
        B = set(boule(Tc, 3)); ok = ok and {frozenset(f(u) for u in T) for T in B} == B
        exl += not ok
    sortie(dict(clause='Q1 (ii)', paires_liees=len(liees), sans_tuile_commune_a_six_pas=sans_tuile, exceptions=exl))

def partie_Q3():
    g, vu = portes(5); n = ex = 0
    for x, (T, k) in g.items():
        if k == 0: continue
        for f in T:
            if f == x: continue
            R2 = retourne(T, f); S = somme(R2); n += 1
            P = porte_S(T, f, S)                                                  # tuile-porte de f comptee depuis R2
            ex += not (f not in R2 and P == T and x in P and hS(x, S) == 1 and hS(f, S) == 3)
    sortie(dict(clause='Q3', couples_parent_enfant=n, exceptions=ex))

def partie_Q4():
    Ti = Tissu(3, cap=2000)
    for e in E: Ti.nait(e, 0)
    for p in range(1, 6):
        for z in sorted(Ti.libres): Ti.nait(z, p)
    rho = {e: 0 for e in E}; n = ex = exh = parent_absent = 0
    for i in sorted(range(5, len(Ti.L)), key=lambda i: h(Ti.L[i])):
        x = Ti.L[i]; avant = [j for j in Ti.vois[i] if Ti.gen[j] < Ti.gen[i]]
        cell = next(c for c in itertools.combinations(avant, 4) if all(b in Ti.vois[a] for a, b in itertools.combinations(c, 2)))
        T = porte(frozenset([Ti.L[j] for j in cell] + [x]), x); par = [f for f in T if f != x]; n += 1
        if any(f not in rho for f in par): parent_absent += 1; continue
        rho[x] = 1 + max(rho[f] for f in par); ex += rho[x] != Ti.gen[i]; exh += h(x) < 1 + 2 * rho[x]
    sortie(dict(clause='Q4', constituants_hors_racine=n, parent_non_ne=parent_absent, palier_different_de_rho=ex, hauteur_sous_1_plus_2_rho=exh,
                tailles_des_paliers=[sum(1 for q in Ti.gen if q == p) for p in range(6)]))

def partie_Q5():
    g, vu = portes(5); par = {x: ([f for f in T if f != x] if k else []) for x, (T, k) in g.items()}; anc = {}
    def A(x):
        if x not in anc:
            s = set()
            for f in par[x]: s.add(f); s |= A(f)
            anc[x] = s
        return anc[x]
    def realise(x, y):
        """Racine, puis les ancetres de x par hauteur croissante, x, les ancetres de y qui manquent, y. Rend : x ne avant y ?"""
        Ti = Tissu(3, cap=600)
        for e in E: Ti.nait(e, 0)
        ordre = sorted(A(x) - RAC, key=h) + [x]; ordre += sorted(A(y) - RAC - set(ordre), key=h) + [y]
        for k, z in enumerate(ordre, 1):
            if z not in Ti.libres or any(f not in Ti.idx for f in par[z]): return None       # pas le cote libre d'une cellule nee, ou parent non ne
            Ti.nait(z, k, lieu=('cellule', par[z][0]))                                      # nait() refuse tout chevauchement
        return Ti.idx[x] < Ti.idx[y]
    C = sorted(x for x in g if g[x][1] >= 1); rng = random.Random(39); paires = []; rejets = 0
    while len(paires) < 300:
        x, y = rng.sample(C, 2)
        if x in A(y) or y in A(x): rejets += 1; continue
        paires.append((x, y))
    ex = sum(1 for x, y in paires if not (realise(x, y) is True and realise(y, x) is True))
    sortie(dict(clause='Q5', constituants=len(C), paires_incomparables=len(paires), paires_comparables_ecartees=rejets, exceptions=ex,
                plus_grand_nombre_d_ancetres=max(len(A(x) - RAC) for x in C)))

def partie_Q6():
    g, vu = portes(4); C = sorted(g); a1 = autre(RAC, E[0]); T1 = retourne(RAC, E[0]); T2 = retourne(T1, E[1])
    for nom, T, d in (('un pas', T1, 1), ('deux pas', T2, 2), ('trois pas, trois positions', retourne(T2, E[2]), 3), ('trois pas, retour sur la premiere position', retourne(T2, a1), 3)):
        assert vu[T] == d; S = somme(T); inv = eg = tot = 0
        for x, y in itertools.combinations(C, 2):
            d0 = h(x) - h(y); d1 = hS(x, S) - hS(y, S); tot += 1; inv += d0 * d1 < 0; eg += d0 * d1 == 0
        sortie(dict(clause='Q6', tuile=nom, paires=tot, ordre_renverse=inv, part=round(inv / tot, 4), egalite_d_un_cote_au_moins=eg))

def partie_Q7Q8(n, G, s0):
    for graine in range(s0, s0 + n):                                              # meme regle et memes tirages que la clause P3 (a) de X-38
        rng = random.Random(graine); t0 = time.time(); Ti = Tissu(3, cap=3 * 2 ** (G - 2) + 8)
        Ti.nait(E[1], 0); Ti.nait(E[2], 1, lieu=('heritage', E[1])); Ti.nait(E[3], 2, lieu=('heritage', E[1])); Ti.nait(E[4], 2, lieu=('heritage', E[2]))
        N = [1, 2, 4]; ferm = [0, 0, 0]; lh = [0.0, 0.0, 0.0]; bloque = None; a, b = E[0], autre(RAC, E[0]); ma, mb = rng.sample(E[1:], 2)
        tuile = {e: RAC for e in E}; tuile[b] = retourne(RAC, a); derniere = {ma: a, mb: b}; f3 = 0
        for z, m in ((a, ma), (b, mb)): f3 += len(Ti.nait(z, 3, lieu=('cellule', m))) - 4
        N.append(len(Ti.L)); ferm.append(f3); lh.append((math.log(h(a)) + math.log(h(b))) / 2)
        for gen in range(4, G + 1):
            nes = Ti.idx; cand = {}
            for c in list(Ti.L):
                if c in derniere: l = derniere[c]; cand[c] = [(z, m, Tz) for (z, m, Tz) in filles_propres(tuile[l], l, nes) if m != c]
                else: cand[c] = filles_propres(tuile[c], c, nes)
            choix = {}
            if gen == 4:
                adj = {c: {z for (z, m, Tz) in cand[c]} for c in cand}; ap = couplage(list(cand), adj, rng)
                for c, z in ap.items(): choix[c] = next(t for t in cand[c] if t[0] == z)
            else:
                pris = set(); ordre = list(cand); rng.shuffle(ordre)
                for c in ordre:
                    lib = [t for t in cand[c] if t[0] not in pris]
                    if lib: t = rng.choice(lib); choix[c] = t; pris.add(t[0])
            if len(choix) < len(cand): bloque = gen; break
            for c, (z, m, Tz) in choix.items(): tuile[z] = Tz; derniere[c] = z
            fg = 0; lg = 0.0
            for c, (z, m, Tz) in choix.items(): fg += len(Ti.nait(z, gen, lieu=('cellule', c))) - 4; lg += math.log(h(z))
            N.append(len(Ti.L)); ferm.append(fg); lh.append(lg / len(choix))
        sortie(dict(clause='Q7Q8', graine=graine, N=N, fermetures=ferm, moyenne_ln_hauteur=[round(v, 5) for v in lh], blocage=bloque,
                    plus_grande_hauteur=max(h(x) for x in Ti.L), duree_s=round(time.time() - t0, 1)))

def partie_bilan(fichiers):
    R = [json.loads(l) for f in fichiers for l in open(f) if l.strip()]; R = [r for r in R if r.get('clause') == 'Q7Q8']; G = len(R[0]['N']) - 1
    att = [1, 2, 4, 6] + [3 * 2 ** (g - 2) for g in range(4, G + 1)]; b = [att[0]] + [att[g] - att[g - 1] for g in range(1, G + 1)]
    taux = [round(sum(r['fermetures'][g] for r in R) / (len(R) * b[g]), 4) for g in range(G + 1)]
    cum12 = [sum(r['fermetures'][:13]) / r['N'][12] for r in R] if G >= 12 else []
    sortie(dict(clause='Q7', tirages=len(R), graines=sorted(r['graine'] for r in R), suites_exactes=sum(r['N'] == att for r in R), blocages=sum(r['blocage'] is not None for r in R),
                fermetures_avant_la_generation_4=sum(sum(r['fermetures'][:4]) for r in R), premiere_generation_avec_fermeture=min(next(g for g, c in enumerate(r['fermetures']) if c) for r in R),
                fermetures_cumulees_sur_N_generation_12=[round(min(cum12), 4), round(max(cum12), 4)] if cum12 else None,
                taux_fermetures_par_naissance_par_generation=taux, rapport_taux_derniere_generation_sur_generation_9=round(taux[G] / taux[9], 4),
                fermetures_cumulees_moyennes=round(sum(sum(r['fermetures']) for r in R) / len(R), 1)))
    m = [sum(r['moyenne_ln_hauteur'][g] for r in R) / len(R) for g in range(G + 1)]; xs = list(range(6, G + 1)); ys = [m[g] for g in xs]
    mx = sum(xs) / len(xs); my = sum(ys) / len(ys); sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys)); syy = sum((y - my) ** 2 for y in ys)
    pente = sxy / sxx; r2 = sxy * sxy / (sxx * syy)
    sortie(dict(clause='Q8', moyenne_ln_hauteur_par_generation=[round(v, 4) for v in m], generations_ajustees=[6, G], pente=round(pente, 4), R2=round(r2, 5),
                facteur_par_generation=round(math.exp(pente), 4), exposant_ln_facteur_sur_ln_2=round(pente / math.log(2), 4),
                pentes_locales=[round(m[g] - m[g - 1], 4) for g in range(5, G + 1)], plus_grande_hauteur=max(r['plus_grande_hauteur'] for r in R)))

def partie_Q9(n):
    Ti = Tissu(3, cap=40000 if n >= 6 else 2000); nais = []; ferm = []
    for e in E: Ti.nait(e, 0)
    for p in range(1, n + 1):
        nouv = sorted(Ti.libres); k = 0
        for z in nouv: k += len(Ti.nait(z, p)) - 4
        nais.append(len(nouv)); ferm.append(k)
    sortie(dict(clause='Q9', naissances_par_palier=nais, fermetures_par_palier=ferm, taux=[round(k / b, 4) for k, b in zip(ferm, nais)],
                naissances_cumulees=sum(nais), fermetures_cumulees=sum(ferm)))

if __name__ == '__main__':
    a = sys.argv[1:]; p = a[0]
    if p == 'Q1': partie_Q1()
    elif p == 'Q3': partie_Q3()
    elif p == 'Q4': partie_Q4()
    elif p == 'Q5': partie_Q5()
    elif p == 'Q6': partie_Q6()
    elif p == 'Q7Q8': partie_Q7Q8(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
    elif p == 'bilan': partie_bilan(a[1:])
    elif p == 'Q9': partie_Q9(int(a[1]))
