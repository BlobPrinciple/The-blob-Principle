#!/usr/bin/env python3
"""X-40, LES ETAGES : la charge de l'auteur (c = 6 - n, tome V343 du master) lue sur la surface du tissu de contact de rang 3,
le clic, le mur du paroxysme, les barreaux jusqu'a l'atome.
Prediction scellee : x40_les_etages_prediction.txt (SHA-256 614cfa2d...3ae2e8fa), poussee avant ce calcul (commit 988b305).
Ce programme importe x38_chaine.py (arithmetique exacte ; numpy ne sert qu'a des produits d'entiers bornes).
 S3 [d]           : tuiles a distance 0..d de R (7) : nombre de descentes ; chaque tuile a deux descentes ferme un anneau et un seul.
 paliers n        : regle ou toutes les cellules enfantent, paliers 0 a n (6) : S1, S2, S3, S4, S6.
 T35 n g [s0]     : regle de T35 (memes tirages que X-38 et X-39), n graines a partir de s0, g generations : S1, S2, S3, S5, S6.
 bilanT35 f...    : bilan des sorties T35, compare aux fermetures de X-39 (fichiers x39_Q7Q8_*.out du meme dossier).
 T46              : le mur du paroxysme, regle synchrone, par enumeration : S7.
 mur n [s0]       : le mur, balayages asynchrones, n graines a partir de s0 : S8.
 bilanmur f...    : bilan des sorties du mur.
 barreaux         : S9, arithmetique.
Surface : cellules nees qui ont un cote libre. Coordination n(u,v) : nombre de cellules de la surface qui contiennent le lien.
Charge : c = 6 - n. Anneau ferme : compte par les liens de fermeture (voisins nes au-dela des quatre parents, a la naissance).
Ajouts non scelles, signales dans les sorties : les charges selon l'age du lien ; l'option d'entiers exacts (Monde(exact=True)), posee apres un
premier lancement du mur arrete par la garde des entiers (hauteurs au-dela de 2^55 le long des brins).
Claude, 1er decembre 2026."""
import itertools, json, math, os, random, sys, time
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                   # lance avec python3 -I
from x38_chaine import E, RAC, somme, autre, retourne, h, sortie, porte, boule, couplage, filles_propres, cotes3

comb = itertools.combinations

class Monde:
    """Constituants nes, voisins, cellules nees et leurs deux cotes, surface, coordination de chaque lien, tuiles nees."""
    def __init__(self, cap, exact=False):
        self.exact = exact; ty = object if exact else np.int64                    # exact : entiers de Python (aucune borne), pour les chaines profondes du mur
        self.L = []; self.idx = {}; self.M = np.zeros((cap, 5), dtype=ty); self.S = np.zeros(cap, dtype=ty)
        self.vois = []; self.gen = []; self.cote = {}; self.libre = {}; self.lieux = []; self.surf = set(); self.sans = set(); self.n = {}
        self.F = 0; self.ouvertes = []; self.tuiles = 0; self.fermees = 0; self.delais = Counter(); self.touche = None
        self.naiss_b = 0; self.exc_b = 0; self.exc_struct = 0; self.k_par_naissance = Counter(); self.sans_total = 0
    def _plus(self, C):
        self.surf.add(C)
        for l in comb(C, 2):
            self.n[l] = self.n.get(l, 0) + 1
            if self.touche is not None: self.touche[l] = self.touche.get(l, 0) + 1
    def _moins(self, C):
        self.surf.discard(C)
        for l in comb(C, 2):
            self.n[l] -= 1
            if self.touche is not None: self.touche[l] = self.touche.get(l, 0) - 1
    def voisins_nes(self, x):
        i = len(self.L)
        if not i: return []
        if not self.exact: assert int(np.abs(self.M[:i]).max()) * max(1, max(abs(c) for c in x)) < 2 ** 55
        p = 2 * (self.M[:i] @ np.array(x, dtype=self.M.dtype)) - self.S[:i] * sum(x)
        assert int(p.max()) <= -1, ('CHEVAUCHEMENT', x, self.L[int(p.argmax())], int(p.max()))
        return [int(j) for j in np.nonzero(p == -1)[0]]
    def nait(self, x, g):
        i = len(self.L); assert x not in self.idx
        nb = self.voisins_nes(x); V = self.vois
        tri = [t for t in comb(nb, 3) if t[1] in V[t[0]] and t[2] in V[t[0]] and t[2] in V[t[1]]]
        quads = [q for q in comb(nb, 4) if all(b in V[a] for a, b in comb(q, 2))]
        verif = None
        if i >= 5 and quads:                                                       # T45 (b), (c) : parents, partenaires, charges avant
            T = porte(frozenset(self.L[a] for a in quads[0]) | {x}, x); ok = all(v in self.idx for v in T if v != x)
            P = tuple(sorted(self.idx[v] for v in T if v != x)) if ok else None; part = [v for v in nb if ok and v not in P]; tau = {}
            for v in part:
                qs = [q for q in quads if v in q]
                if len(qs) != 1 or not set(qs[0]) - {v} <= set(P): ok = False; break
                tau[v] = tuple(a for a in qs[0] if a != v)
            if ok and P in quads and len(quads) == 1 + len(part): verif = (P, part, tau, {l: 6 - self.n[l] for l in comb(nb, 2) if l in self.n})
            else: self.exc_struct += 1
        self.L.append(x); self.idx[x] = i; self.M[i] = x; self.S[i] = sum(x); V.append(set(nb)); self.gen.append(g); self.lieux.append(set())
        for j in nb: V[j].add(i)
        self.touche = {} if verif else None
        for C in self.libre.pop(x, ()):                                            # cellules nees dont x etait un cote libre
            for a in C: self.lieux[a].discard(x)
            if C in self.sans: self.sans.discard(C); self._plus(C)
            else: assert C in self.surf; self._moins(C)
        for t in tri:                                                              # cellules nouvelles : x et trois voisins tous lies
            C = t + (i,); s1, s2 = cotes3([self.L[a] for a in C]); self.cote[C] = (s1, s2); k = 0
            for s in (s1, s2):
                if s in self.idx: k += 1
                else:
                    self.libre.setdefault(s, set()).add(C)
                    for a in C: self.lieux[a].add(s)
            if k == 1: self._plus(C)
            elif k == 0: self.sans.add(C); self.sans_total += 1
        for q in quads: self.ouvertes.append((q + (i,), g)); self.tuiles += 1
        if i >= 5 and len(nb) >= 4: self.F += len(nb) - 4; self.k_par_naissance[len(nb) - 4] += 1
        if verif:
            P, part, tau, avant = verif; self.naiss_b += 1; att = {}                # coordination attendue apres l'evenement
            for p in P: att[(p, i)] = 3 + sum(1 for v in part if p in tau[v])
            for v in part: att[(v, i)] = 3
            for l in comb(P, 2): att[l] = 6 - (avant[l] - 1 + sum(1 for v in part if l[0] in tau[v] and l[1] in tau[v]))
            for v in part:
                for t in tau[v]: l = (min(v, t), max(v, t)); att[l] = 6 - (avant[l] - 1)
            bon = all(self.n.get(l) == a for l, a in att.items()) and all(l in att for l, d in self.touche.items() if d != 0)
            self.exc_b += (not bon)
        self.touche = None
        return nb
    def par_age(self, g):
        """AJOUT NON SCELLE. Charges des liens selon leur age (etape g moins l'etape de naissance du plus jeune des deux constituants)."""
        A = {}
        for a in range(len(self.L)):
            for b in self.vois[a]:
                if a < b: A.setdefault(g - max(self.gen[a], self.gen[b]), Counter())[6 - self.n.get((a, b), 0)] += 1
        return {str(k): dict(liens=sum(v.values()), charges={str(c): x for c, x in sorted(v.items(), reverse=True)}, charge_moyenne=round(sum(c * x for c, x in v.items()) / sum(v.values()), 4),
                             part_negative_ou_nulle=round(sum(x for c, x in v.items() if c <= 0) / sum(v.values()), 4)) for k, v in sorted(A.items())}
    def clic(self, g):
        """Tuiles fermees : leurs cinq cellules sont recouvertes (ni a la surface, ni sans cote ne)."""
        reste = []
        for T, gt in self.ouvertes:
            if all(C not in self.surf and C not in self.sans for C in comb(T, 4)): self.fermees += 1; self.delais[g - gt] += 1
            else: reste.append((T, gt))
        self.ouvertes = reste
    def etat(self, g):
        N = len(self.L); V = self.vois; liens = sum(len(v) for v in V) // 2; gauss = 0; hors = 0; spec = Counter()
        for a in range(N):
            s = 0
            for b in V[a]:
                n = self.n.get((a, b) if a < b else (b, a), 0); s += 6 - n
                if a < b: spec[6 - n] += 1; hors += (n < 3)
            gauss += (s != 12)
        assert sum(self.n.values()) == 6 * len(self.surf)
        neg = sum(v for c, v in spec.items() if c < 0); nul = spec.get(0, 0)
        return dict(etape=g, N=N, liens=liens, liens_attendus=4 * N - 10 + self.F, cellules_de_surface=len(self.surf), surface_attendue=3 * N - 10 + self.F, anneaux_fermes=self.F,
                    constituants_dont_la_somme_des_charges_n_est_pas_12=gauss, liens_hors_surface=hors, cellules_sans_cote_ne=len(self.sans),
                    spectre={str(c): v for c, v in sorted(spec.items(), reverse=True)}, part_charge_negative_ou_nulle=round((neg + nul) / liens, 4), part_charge_negative=round(neg / liens, 4),
                    charge_moyenne=round(sum(c * v for c, v in spec.items()) / liens, 4), plus_petite_charge=min(spec), tuiles_nees=self.tuiles, tuiles_fermees=self.fermees,
                    part_tuiles_fermees=round(self.fermees / self.tuiles, 4))

def depart(Mo):
    """Generations 0, 1, 2 du laboratoire : e1 ; e2 ; e3 et e4 (le premier tetraedre K)."""
    Mo.nait(E[1], 0); Mo.nait(E[2], 1); Mo.nait(E[3], 2); Mo.nait(E[4], 2)

# ---------------------------------------------------------------------------------------------------------------- S3
def partie_S3(D):
    t0 = time.time(); tous = boule(RAC, D); par = {d: Counter() for d in range(D + 1)}; anneau_ok = 0; anneau_bad = 0
    for T, d in tous.items():
        desc = [f for f in T if tous.get(retourne(T, f), d + 1) == d - 1]; par[d][len(desc)] += 1
        if len(desc) == 2:
            u, v = desc; tau = T - {u, v}; T2 = retourne(T, v); T4 = retourne(T, u)                   # T2 contient u, T4 contient v
            d2 = [f for f in T2 if tous[retourne(T2, f)] == d - 2]; d4 = [f for f in T4 if tous[retourne(T4, f)] == d - 2]
            ok = (d2 == [u] and d4 == [v])
            if ok:
                T1 = retourne(T2, u); T5 = retourne(T4, v); x12 = next(iter(T2 - tau - {u})); x45 = next(iter(T4 - tau - {v}))
                ok = (x12 in T1 and x45 in T5 and tous[T1] == d - 2 and tous[T5] == d - 2 and retourne(T1, x12) == retourne(T5, x45) and tous[retourne(T1, x12)] == d - 3 and tau <= retourne(T1, x12))
            anneau_ok += ok; anneau_bad += (not ok)
    sortie(dict(clause='S3', profondeur=D, tuiles_par_distance=[sum(par[d].values()) for d in range(D + 1)], sans_descente=[par[d][0] for d in range(D + 1)], une_descente=[par[d][1] for d in range(D + 1)],
                deux_descentes=[par[d][2] for d in range(D + 1)], trois_descentes_ou_plus=[sum(v for k, v in par[d].items() if k >= 3) for d in range(D + 1)],
                tuiles_a_deux_descentes_qui_ferment_un_anneau_et_un_seul=anneau_ok, autres=anneau_bad, duree_s=round(time.time() - t0, 1)))

# ---------------------------------------------------------------------------------------------------------------- paliers
def partie_paliers(n):
    t0 = time.time(); Mo = Monde(cap=40000 if n >= 6 else 8000)
    for e in E: Mo.nait(e, 0)
    Mo.clic(0); lignes = [Mo.etat(0)]; rac = [(a, b) for a, b in comb(range(5), 2)]; lignes[0]['charges_des_liens_de_la_racine'] = sorted({6 - Mo.n[l] for l in rac})
    for p in range(1, n + 1):
        nouv = sorted(Mo.libre)
        for z in nouv: Mo.nait(z, p)
        Mo.clic(p); e = Mo.etat(p); e['naissances'] = len(nouv); e['charges_des_liens_de_la_racine'] = sorted({6 - Mo.n[l] for l in rac}); lignes.append(e)
        if p == n: e['ajout_non_scelle_charges_par_age'] = Mo.par_age(p)
        sortie(dict(clause='S1S4S6', regle='toutes les cellules', **e))
    sortie(dict(clause='S2S3', regle='toutes les cellules', paliers=n, naissances_controlees=Mo.naiss_b, exceptions_a_T45_b=Mo.exc_b, naissances_hors_structure=Mo.exc_struct,
                anneaux_fermes_par_naissance={str(k): v for k, v in sorted(Mo.k_par_naissance.items())}, plus_grand_nombre_d_anneaux_fermes_par_une_naissance=max(Mo.k_par_naissance),
                cellules_nees_sans_cote_ne=Mo.sans_total, delais_de_fermeture_des_tuiles={str(k): v for k, v in sorted(Mo.delais.items())}, duree_s=round(time.time() - t0, 1)))

# ---------------------------------------------------------------------------------------------------------------- T35
def partie_T35(n, G, s0):
    for graine in range(s0, s0 + n):                                              # meme regle et memes tirages que P3 (a) de X-38 et Q7 de X-39
        rng = random.Random(graine); t0 = time.time(); Mo = Monde(cap=3 * 2 ** (G - 2) + 8); depart(Mo)
        a, b = E[0], autre(RAC, E[0]); ma, mb = rng.sample(E[1:], 2); tuile = {e: RAC for e in E}; tuile[b] = retourne(RAC, a); derniere = {ma: a, mb: b}; ferm = [0, 0, 0]; bloque = None
        for z in (a, b): Mo.nait(z, 3)
        ferm.append(Mo.F); Mo.clic(3); lignes = [Mo.etat(3)]
        for gen in range(4, G + 1):
            nes = Mo.idx; cand = {}
            for c in list(Mo.L):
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
            f0 = Mo.F
            for c, (z, m, Tz) in choix.items(): Mo.nait(z, gen)
            ferm.append(Mo.F - f0); Mo.clic(gen); lignes.append(Mo.etat(gen))
        lignes[-1]['ajout_non_scelle_charges_par_age'] = Mo.par_age(lignes[-1]['etape'])
        sortie(dict(clause='T35', graine=graine, N=[1, 2, 4] + [e['N'] for e in lignes], fermetures=ferm, blocage=bloque, etapes=lignes, naissances_controlees=Mo.naiss_b, exceptions_a_T45_b=Mo.exc_b,
                    naissances_hors_structure=Mo.exc_struct, anneaux_fermes_par_naissance={str(k): v for k, v in sorted(Mo.k_par_naissance.items())}, cellules_nees_sans_cote_ne_premier_tetraedre_compris=Mo.sans_total,
                    delais_de_fermeture_des_tuiles={str(k): v for k, v in sorted(Mo.delais.items())}, duree_s=round(time.time() - t0, 1)))

def partie_bilanT35(fichiers):
    R = [json.loads(l) for f in fichiers for l in open(f) if l.strip()]; R = [r for r in R if r.get('clause') == 'T35']; R.sort(key=lambda r: r['graine'])
    ici = os.path.dirname(os.path.abspath(__file__)); X39 = {}
    for f in sorted(os.listdir(ici)):
        if f.startswith('x39_Q7Q8_') and f.endswith('.out') and 'bilan' not in f:
            for l in open(os.path.join(ici, f)):
                if l.strip():
                    d = json.loads(l)
                    if d.get('clause') == 'Q7Q8': X39[d['graine']] = d
    memes = sum(1 for r in R if r['graine'] in X39 and X39[r['graine']]['fermetures'][:len(r['fermetures'])] == r['fermetures'] and X39[r['graine']]['N'][:len(r['N'])] == r['N'])
    G = max(e['etape'] for r in R for e in r['etapes']); E_ = lambda r, g: next(e for e in r['etapes'] if e['etape'] == g)
    def plage(cle, g): v = [E_(r, g)[cle] for r in R]; return [min(v), max(v)]
    prem0 = [min(e['etape'] for e in r['etapes'] if e['part_charge_negative_ou_nulle'] > 0) for r in R]; premn = [min(e['etape'] for e in r['etapes'] if e['part_charge_negative'] > 0) for r in R]
    kk = Counter()
    for r in R:
        for k, v in r['anneaux_fermes_par_naissance'].items(): kk[k] += v
    dl = Counter()
    for r in R:
        for k, v in r['delais_de_fermeture_des_tuiles'].items(): dl[k] += v
    sortie(dict(clause='S1S2S3', regle='T35', tirages=len(R), graines=[r['graine'] for r in R], generations=G, blocages=sum(r['blocage'] is not None for r in R),
                etapes_controlees=sum(len(r['etapes']) for r in R), etapes_ou_un_constituant_n_a_pas_la_somme_12=sum(1 for r in R for e in r['etapes'] if e['constituants_dont_la_somme_des_charges_n_est_pas_12']),
                etapes_ou_liens_differe_de_4N_moins_10_plus_F=sum(1 for r in R for e in r['etapes'] if e['liens'] != e['liens_attendus']),
                etapes_ou_surface_differe_de_3N_moins_10_plus_F=sum(1 for r in R for e in r['etapes'] if e['cellules_de_surface'] != e['surface_attendue']),
                etapes_avec_un_lien_hors_surface=sum(1 for r in R for e in r['etapes'] if e['liens_hors_surface']), etapes_avec_une_cellule_sans_cote_ne=sum(1 for r in R for e in r['etapes'] if e['cellules_sans_cote_ne']),
                tirages_aux_memes_fermetures_que_X39=memes, tirages_compares=sum(1 for r in R if r['graine'] in X39), naissances_controlees=sum(r['naissances_controlees'] for r in R),
                exceptions_a_T45_b=sum(r['exceptions_a_T45_b'] for r in R), naissances_hors_structure=sum(r['naissances_hors_structure'] for r in R), anneaux_fermes_par_naissance=dict(sorted(kk.items()))))
    sortie(dict(clause='S5', regle='T35', premiere_generation_a_charge_negative_ou_nulle=[min(prem0), max(prem0)], premiere_generation_a_charge_negative=[min(premn), max(premn)],
                part_charge_negative_ou_nulle={str(g): plage('part_charge_negative_ou_nulle', g) for g in range(4, G + 1)}, part_charge_negative={str(g): plage('part_charge_negative', g) for g in range(4, G + 1)},
                charge_moyenne={str(g): plage('charge_moyenne', g) for g in range(9, G + 1)}, plus_petite_charge_derniere_generation=plage('plus_petite_charge', G),
                spectre_moyen_derniere_generation={c: round(sum(E_(r, G)['spectre'].get(c, 0) / E_(r, G)['liens'] for r in R) / len(R), 4) for c in sorted({c for r in R for c in E_(r, G)['spectre']}, key=int, reverse=True)}))
    ages = sorted({a for r in R for a in E_(r, G).get('ajout_non_scelle_charges_par_age', {})}, key=int)
    if ages: sortie(dict(ajout_non_scelle='charges selon l age du lien, regle de T35, derniere generation', par_age={a: dict(
        charge_moyenne=round(sum(E_(r, G)['ajout_non_scelle_charges_par_age'][a]['charge_moyenne'] for r in R if a in E_(r, G)['ajout_non_scelle_charges_par_age']) / sum(1 for r in R if a in E_(r, G)['ajout_non_scelle_charges_par_age']), 3),
        part_negative_ou_nulle=round(sum(E_(r, G)['ajout_non_scelle_charges_par_age'][a]['part_negative_ou_nulle'] for r in R if a in E_(r, G)['ajout_non_scelle_charges_par_age']) / sum(1 for r in R if a in E_(r, G)['ajout_non_scelle_charges_par_age']), 4)) for a in ages}))
    sortie(dict(clause='S6', regle='T35', part_tuiles_fermees={str(g): plage('part_tuiles_fermees', g) for g in range(4, G + 1)}, tuiles_nees_derniere_generation=plage('tuiles_nees', G),
                tuiles_fermees_derniere_generation=plage('tuiles_fermees', G), delais_de_fermeture=dict(sorted(dl.items(), key=lambda t: int(t[0])))))

# ---------------------------------------------------------------------------------------------------------------- le mur
def permis(Mo, z):
    """Sous le mur : (la naissance de z laisse toutes les charges >= 0, parents de z). (False, None) si un parent n'est pas ne."""
    cells = Mo.libre.get(z)
    if not cells: return False, None
    T = porte(frozenset(Mo.L[a] for a in next(iter(cells))) | {z}, z)
    if not all(v in Mo.idx for v in T if v != z): return False, None
    P = tuple(sorted(Mo.idx[v] for v in T if v != z)); part = sorted(set().union(*cells) - set(P)); tau = {v: [p for p in P if p in Mo.vois[v]] for v in part}
    assert P in cells and all(len(t) == 3 for t in tau.values()), 'structure inattendue'
    c = lambda a, b: 6 - Mo.n[(a, b) if a < b else (b, a)]
    for p, q in comb(P, 2):
        if c(p, q) - 1 + sum(1 for v in part if p in tau[v] and q in tau[v]) < 0: return False, P
    for v in part:
        for t in tau[v]:
            if c(v, t) - 1 < 0: return False, P
    return True, P

def depart6():
    Mo = Monde(cap=64); depart(Mo); Mo.nait(E[0], 3); Mo.nait(autre(RAC, E[0]), 3); return Mo

def partie_T46():
    t0 = time.time(); Mo = depart6(); places = sorted(Mo.libre); info = {z: permis(Mo, z) for z in places}; assert len(places) == 8 and all(ok for ok, P in info.values())
    base = {l: 6 - n for l, n in Mo.n.items()}
    def faisable(Sx):
        c = dict(base)
        for z in Sx:
            for l in comb(info[z][1], 2): c[l] -= 1
        if min(c.values()) < 0: return False
        de = {}                                                                    # une naissance par porteur : appariement places -> meres (parents)
        def essaie(z, vu):
            for m in info[z][1]:
                if m in vu: continue
                vu.add(m)
                if m not in de or essaie(de[m], vu): de[m] = z; return True
            return False
        return all(essaie(z, set()) for z in Sx)
    fais = [frozenset(Sx) for k in range(9) for Sx in comb(places, k) if faisable(Sx)]; fs = set(fais)
    maxi = [Sx for Sx in fais if not any((Sx | {z}) in fs for z in places if z not in Sx)]; res = []
    for Sx in maxi:
        M2 = depart6()
        for z in sorted(Sx): ok, P = permis(M2, z); assert ok; M2.nait(z, 4)
        suiv = sorted(M2.libre); perm = [z for z in suiv if permis(M2, z)[0]]
        res.append(dict(naissances=len(Sx), constituants=len(M2.L), places_offertes_a_la_generation_5=len(suiv), places_permises_a_la_generation_5=len(perm), plus_petite_charge=min(6 - n for n in M2.n.values() if n)))
    tailles = Counter(r['naissances'] for r in res)
    sortie(dict(clause='S7', depart='K, a, b', places_a_la_generation_4=8, ensembles_faisables=len(fais), ensembles_maximaux=len(maxi), par_nombre_de_naissances={str(k): v for k, v in sorted(tailles.items())},
                ensembles_maximaux_sans_aucune_place_permise_ensuite=sum(1 for r in res if r['places_permises_a_la_generation_5'] == 0), constituants_au_gel=sorted({r['constituants'] for r in res}),
                detail=sorted(res, key=lambda r: r['naissances'])[:2] + sorted(res, key=lambda r: -r['naissances'])[:1], duree_s=round(time.time() - t0, 1)))
    Mo = Monde(cap=64)                                                             # depuis R, toutes les cellules enfantent, sous le mur
    for e in E: Mo.nait(e, 0)
    pal = []
    for p in (1, 2):
        nouv = sorted(Mo.libre); k = 0
        for z in nouv:
            if permis(Mo, z)[0]: Mo.nait(z, p); k += 1
        pal.append(dict(palier=p, places=len(nouv), naissances_permises=k, constituants=len(Mo.L), charges_des_liens_de_la_racine=sorted({6 - Mo.n[l] for l in comb(range(5), 2)})))
    sortie(dict(clause='S7', depart='R, toutes les cellules, sous le mur', paliers=pal))

def partie_mur(n, s0, Nmax=4000, Smax=80):
    tailles = [250, 500, 1000, 2000, 4000]
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Mo = Monde(cap=Nmax + 64, exact=True); depart(Mo); Mo.nait(E[0], 3); Mo.nait(autre(RAC, E[0]), 3); bal = []; lect = {}; gel = None; essais = 0
        for s in range(1, Smax + 1):
            meres = list(range(len(Mo.L))); rng.shuffle(meres); nais = 0; emp = 0; f0 = Mo.F; tronque = False; tente = 0
            for m in meres:
                cands = []; tente += 1
                for z in sorted(Mo.lieux[m]):
                    ok, P = permis(Mo, z); essais += 1
                    if ok and m in P: cands.append(z)
                if cands: Mo.nait(rng.choice(cands), 3 + s); nais += 1
                else: emp += 1
                if len(Mo.L) >= Nmax: tronque = (tente < len(meres)); break
            N = len(Mo.L); bal.append(dict(balayage=s, N=N, naissances=nais, empeches=emp, tentatives=tente, anneaux_fermes=Mo.F - f0, tronque=tronque))
            for t in tailles:
                if N >= t and t not in lect: lect[t] = dict(balayage=s, N=N, anneaux_fermes=Mo.F, anneaux_par_naissance=round(Mo.F / (N - 6), 4))
            if nais == 0: gel = s; break
            if N >= Nmax: break
        e = Mo.etat(3 + len(bal)); spec = e['spectre']
        sortie(dict(clause='S8', graine=graine, N_final=len(Mo.L), balayages=len(bal), gel_au_balayage=gel, suite_N=[b['N'] for b in bal], naissances=[b['naissances'] for b in bal], empeches=[b['empeches'] for b in bal],
                    tentatives=[b['tentatives'] for b in bal], anneaux=[b['anneaux_fermes'] for b in bal], dernier_balayage_tronque=bal[-1]['tronque'], lectures={str(t): v for t, v in lect.items()},
                    anneaux_fermes=Mo.F, anneaux_par_naissance=round(Mo.F / max(1, len(Mo.L) - 6), 4), spectre=spec, part_charge_nulle=round(spec.get('0', 0) / e['liens'], 4), plus_petite_charge=e['plus_petite_charge'],
                    plus_grande_charge=max(int(c) for c in spec), constituants_dont_la_somme_des_charges_n_est_pas_12=e['constituants_dont_la_somme_des_charges_n_est_pas_12'], liens=e['liens'], liens_attendus=e['liens_attendus'],
                    naissances_controlees=Mo.naiss_b, exceptions_a_T45_b=Mo.exc_b, naissances_hors_structure=Mo.exc_struct, anneaux_fermes_par_naissance_detail={str(k): v for k, v in sorted(Mo.k_par_naissance.items())},
                    part_tuiles_fermees=e['part_tuiles_fermees'], essais_de_places=essais, duree_s=round(time.time() - t0, 1)))

def droite(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n; sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys)); syy = sum((y - my) ** 2 for y in ys)
    return sxy / sxx, (sxy * sxy / (sxx * syy) if syy > 0 else 1.0)

def partie_bilanmur(fichiers):
    R = [json.loads(l) for f in fichiers for l in open(f) if l.strip()]; R = [r for r in R if r.get('clause') == 'S8']; R.sort(key=lambda r: r['graine']); surv = []; geles = []
    for r in R:
        if r['gel_au_balayage'] is not None: geles.append(dict(graine=r['graine'], N=r['N_final'], balayage=r['gel_au_balayage'])); continue
        Ns = r['suite_N'][:-1] if r['dernier_balayage_tronque'] else r['suite_N']; k = min(10, len(Ns)); xs = list(range(len(Ns) - k + 1, len(Ns) + 1)); ys = [math.log(v) for v in Ns[-k:]]
        pe, re_ = droite(xs, ys); pp, rp = droite([math.log(x) for x in xs], ys)
        cinq = list(zip(r['empeches'], r['tentatives']))[:-1][-5:] if r['dernier_balayage_tronque'] else list(zip(r['empeches'], r['tentatives']))[-5:]
        surv.append(dict(graine=r['graine'], N_final=r['N_final'], balayages=r['balayages'], balayages_ajustes=k, facteur_par_balayage=round(math.exp(pe), 4), R2_exponentielle=round(re_, 5), exposant_puissance=round(pp, 3),
                         R2_puissance=round(rp, 5), exponentielle_meilleure=(re_ > rp), part_empeches_cinq_derniers=round(sum(a for a, b in cinq) / sum(b for a, b in cinq), 4), anneaux_par_naissance=r['anneaux_par_naissance'],
                         part_charge_nulle=r['part_charge_nulle'], charges=[r['plus_petite_charge'], r['plus_grande_charge']], lectures=r['lectures']))
    pl = lambda c: [min(s[c] for s in surv), max(s[c] for s in surv)] if surv else None
    lect = {}
    for t in ('250', '500', '1000', '2000', '4000'):
        v = [s['lectures'][t] for s in surv if t in s['lectures']]
        if v: lect[t] = dict(tirages=len(v), balayage=[min(x['balayage'] for x in v), max(x['balayage'] for x in v)], anneaux_par_naissance=[min(x['anneaux_par_naissance'] for x in v), max(x['anneaux_par_naissance'] for x in v)],
                             moyenne_anneaux_par_naissance=round(sum(x['anneaux_par_naissance'] for x in v) / len(v), 4))
    sortie(dict(clause='S8', bilan=True, tirages=len(R), geles=len(geles), geles_a_30_au_plus=sum(1 for g in geles if g['N'] <= 30), detail_des_gels=geles, survivants=len(surv),
                facteur_par_balayage=pl('facteur_par_balayage'), R2_exponentielle=pl('R2_exponentielle'), R2_puissance=pl('R2_puissance'), exposant_puissance=pl('exposant_puissance'),
                exponentielle_meilleure_que_puissance=sum(s['exponentielle_meilleure'] for s in surv), part_empeches_cinq_derniers=pl('part_empeches_cinq_derniers'), anneaux_par_naissance=pl('anneaux_par_naissance'),
                part_charge_nulle=pl('part_charge_nulle'), charges_extremes=[min(s['charges'][0] for s in surv), max(s['charges'][1] for s in surv)] if surv else None, lectures_par_taille=lect,
                exceptions_a_T45_b=sum(r['exceptions_a_T45_b'] for r in R), naissances_hors_structure=sum(r['naissances_hors_structure'] for r in R),
                tirages_ou_un_constituant_n_a_pas_la_somme_12=sum(1 for r in R if r['constituants_dont_la_somme_des_charges_n_est_pas_12']), tirages_ou_liens_differe=sum(1 for r in R if r['liens'] != r['liens_attendus'])))
    sortie(dict(clause='S8', detail_des_survivants=[{k: v for k, v in s.items() if k != 'lectures'} for s in surv]))

# ---------------------------------------------------------------------------------------------------------------- S9
def partie_barreaux():
    lP = 1.616255e-35; ancres = [('arete du master, 4,33e-35 m', 4.33e-35), ('longueur de Planck, 1,616e-35 m', lP), ('maille de DY.4, l_P / 1,947', lP / 1.947)]
    th0 = math.atan(math.sqrt(15) / 3); k = th0 * 3 / math.sqrt(15); out = []
    for nom, Lm in (('zeptometre', 1e-21), ('attometre', 1e-18), ('femtometre', 1e-15), ('angstrom', 1e-10)):
        v = []
        for na, gr in ancres:
            R = Lm / gr; lnh = math.log(R / k); v.append((13 + (lnh - 6.2779) / 0.5571, 6 + (lnh - 4.0474) / 0.5944, 2 + math.log2(R ** 3 / 3), R))
        out.append(dict(longueur=nom, metres=Lm, rapport_au_grain=['%.2e' % x[3] for x in v], tissu_de_contact_regle_T35=[round(min(x[0] for x in v), 1), round(max(x[0] for x in v), 1)],
                        tissu_de_contact_toutes_les_cellules_paliers=[round(min(x[1] for x in v), 1), round(max(x[1] for x in v), 1)], grains_egaux_remplissage_compact=[round(min(x[2] for x in v), 1), round(max(x[2] for x in v), 1)]))
    sortie(dict(clause='S9', nature='estimation : conversion d echelle, arithmetique sur des nombres deja verses', rayon_angulaire_des_spheres_de_la_tuile_reguliere_degres=round(math.degrees(th0), 4),
                coefficient=round(k, 4), ancres=[a for a, _ in ancres], barreaux=out))

if __name__ == '__main__':
    a = sys.argv[1:]; p = a[0]
    if p == 'S3': partie_S3(int(a[1]) if len(a) > 1 else 7)
    elif p == 'paliers': partie_paliers(int(a[1]) if len(a) > 1 else 6)
    elif p == 'T35': partie_T35(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
    elif p == 'bilanT35': partie_bilanT35(a[1:])
    elif p == 'T46': partie_T46()
    elif p == 'mur': partie_mur(int(a[1]), int(a[2]) if len(a) > 2 else 1)
    elif p == 'bilanmur': partie_bilanmur(a[1:])
    elif p == 'barreaux': partie_barreaux()
