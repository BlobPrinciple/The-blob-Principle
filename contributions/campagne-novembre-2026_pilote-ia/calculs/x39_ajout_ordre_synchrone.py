#!/usr/bin/env python3
"""X-39, AJOUT NON SCELLE, ecrit apres le contre-audit.
Question du contre-auditeur : l'ordre des naissances de deux constituants change-t-il aussi entre deux histoires synchrones
(<< partout en meme temps >>), et non seulement entre deux histoires ou l'on nait un a la fois ?
Deux tirages de la regle de T35 (chaque constituant ne se divise a chaque generation), G generations. On compte les paires de
constituants nes dans les deux tirages, hors de la tuile d'origine, dont l'ordre strict des generations est inverse.
Meme regle et memes tirages que x39_temps.py (Q7Q8) et que la clause P3 (a) de X-38. Importe x38_chaine.py.
Usage : x39_ajout_ordre_synchrone.py ordre G graine1 graine2 [graine3 ...]
        x39_ajout_ordre_synchrone.py places G graine1 [graine2 ...]   (G <= 10)
Mode << places >> : pour chaque constituant ne, generation de naissance moins distance de sa tuile-porte a la tuile d'origine ; et si
cet ecart depend du cote du mur de la tuile d'origine oppose a e0 ou se trouve la tuile-porte.
Claude, 30 novembre 2026."""
import itertools, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from x38_chaine import E, RAC, prod, somme, autre, retourne, h, sortie, boule, Tissu, couplage, filles_propres

def histoire(graine, G):
    rng = random.Random(graine); Ti = Tissu(3, cap=3 * 2 ** (G - 2) + 8)
    Ti.nait(E[1], 0); Ti.nait(E[2], 1, lieu=('heritage', E[1])); Ti.nait(E[3], 2, lieu=('heritage', E[1])); Ti.nait(E[4], 2, lieu=('heritage', E[2]))
    a, b = E[0], autre(RAC, E[0]); ma, mb = rng.sample(E[1:], 2); tuile = {e: RAC for e in E}; tuile[b] = retourne(RAC, a); derniere = {ma: a, mb: b}
    Ti.nait(a, 3, lieu=('cellule', ma)); Ti.nait(b, 3, lieu=('cellule', mb))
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
        assert len(choix) == len(cand)
        for c, (z, m, Tz) in choix.items(): tuile[z] = Tz; derniere[c] = z
        for c, (z, m, Tz) in choix.items(): Ti.nait(z, gen, lieu=('cellule', c))
    return {x: Ti.gen[i] for i, x in enumerate(Ti.L)}

def places(G, graines):
    vu = boule(RAC, G - 2); porte = {}; n0 = tuple(a - b for a, b in zip(E[0], autre(RAC, E[0])))          # mur de R oppose a e0
    for T, k in sorted(vu.items(), key=lambda t: t[1]):
        for x in T:
            if x not in porte: porte[x] = (T, k)
    H = {s: histoire(s, G) for s in graines}
    for s in graines:
        ecarts = {}; hors = 0
        for x, g in H[s].items():
            if g < 3: continue                                                    # les quatre du premier tetraedre
            T, k = porte[x]; au_dela = prod(somme(T), n0) < 0; ecarts[(g - k, au_dela)] = ecarts.get((g - k, au_dela), 0) + 1
        sortie(dict(ajout='generation moins distance de la tuile-porte', generations=G, graine=s, constituants_nes_depuis_la_generation_3=sum(ecarts.values()),
                    effectifs_par_ecart_et_cote_du_mur=[[e, 'au-dela du mur' if c else 'en deca du mur', n] for (e, c), n in sorted(ecarts.items())]))
    for s1, s2 in itertools.combinations(graines, 2):
        communs = (set(H[s1]) & set(H[s2])) - RAC
        sortie(dict(ajout='meme place, deux histoires', graines=[s1, s2], nes_dans_les_deux_hors_de_la_tuile_d_origine=len(communs),
                    nes_a_des_generations_differentes=sum(H[s1][x] != H[s2][x] for x in communs)))

if __name__ == '__main__':
    mode = sys.argv[1]; G = int(sys.argv[2]); graines = [int(s) for s in sys.argv[3:]]
    if mode == 'places': places(G, graines); sys.exit(0)
    H = {s: histoire(s, G) for s in graines}
    for s1, s2 in itertools.combinations(graines, 2):
        g1, g2 = H[s1], H[s2]; communs = sorted((set(g1) & set(g2)) - RAC, key=lambda x: (h(x), x)); inv = 0; ex = None
        for x, y in itertools.combinations(communs, 2):
            if (g1[x] - g1[y]) * (g2[x] - g2[y]) < 0:
                inv += 1
                if ex is None: ex = dict(x=x, y=y, generations_tirage_1=[g1[x], g1[y]], generations_tirage_2=[g2[x], g2[y]])
        sortie(dict(ajout='ordre des naissances entre deux histoires synchrones', generations=G, graines=[s1, s2], constituants_par_histoire=len(g1),
                    nes_dans_les_deux_hors_de_la_tuile_d_origine=len(communs), paires=len(communs) * (len(communs) - 1) // 2, paires_d_ordre_inverse=inv, exemple=ex))
