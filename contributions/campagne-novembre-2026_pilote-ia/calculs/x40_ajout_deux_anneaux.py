#!/usr/bin/env python3
"""X-40, AJOUT NON SCELLE, ecrit pendant la redaction du carnet. Deux questions que les calculs scelles laissaient ouvertes.
(1) T45 (c) dit qu'une naissance ferme 0, 1 ou 2 anneaux ; aucune des 191 455 naissances des regles essayees n'en ferme deux.
    Le cas existe-t-il ? Oui : il suffit que les deux cousines d'un constituant naissent avant lui.
(2) T45 est enonce pour tout ensemble clos par ascendance ; les calculs scelles n'en eprouvent que trois regles.
 construit      : la construction la plus courte. T3 = R retournee en a, b, a (tuile a deux descentes xa, xb) ; z = l'autre cote de T3
                  au-dela d'un membre de son triple ; va, vb = les deux cousines de z. On fait naitre l'ascendance de va et de vb, puis z.
 hasard n s0 B  : n tirages a partir de s0, B naissances chacun. A chaque pas, une place tiree au hasard, a chances egales, parmi
                  toutes celles dont les quatre parents sont nes. Controle de T45 (a), (b), (c) par les memes compteurs que x40_etages.py.
Claude, 1er decembre 2026."""
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                   # lance avec python3 -I
from x38_chaine import E, RAC, autre, retourne, porte, sortie
from x40_etages import Monde, comb

def ascendance(x, tuile, vus, ordre):
    """Les parents avant les enfants. tuile : une tuile qui contient x."""
    if x in vus: return
    vus.add(x)
    if x not in RAC:
        T = porte(tuile, x)
        for p in sorted(T - {x}): ascendance(p, T, vus, ordre)
    ordre.append(x)

def partie_construit():
    a, b, i = E[0], E[1], E[2]
    T1 = retourne(RAC, a); xa1 = autre(RAC, a)                                    # R s_a
    T2 = retourne(T1, b); xb = autre(T1, b)                                       # R s_a s_b
    T3 = retourne(T2, xa1); xa = autre(T2, xa1)                                   # R s_a s_b s_a : deux descentes, xa et xb
    T4 = retourne(T3, i); z = autre(T3, i)                                        # tuile-porte de z
    assert porte(T4, z) == T4
    Ta = retourne(T4, xa); va = autre(T4, xa); Tb = retourne(T4, xb); vb = autre(T4, xb)
    vus = set(); ordre = []
    for x, T in ((va, Ta), (vb, Tb)): ascendance(x, T, vus, ordre)
    assert z not in vus and all(p in vus for p in T4 - {z})                      # z n'est l'ancetre de personne ; ses quatre parents sont la
    Mo = Monde(cap=64)
    for e in E: Mo.nait(e, 0)
    g = 0
    for x in ordre:
        if x not in Mo.idx: g += 1; Mo.nait(x, g)
    P = sorted(Mo.idx[p] for p in T4 - {z}); N0 = len(Mo.L); e0 = Mo.etat(g)
    avant = {l: 6 - Mo.n[l] for l in comb(P, 2)}; k_avant = dict(Mo.k_par_naissance)
    nb = Mo.nait(z, g + 1); iz = Mo.idx[z]; part = [v for v in nb if v not in P]; e1 = Mo.etat(g + 1)
    apres = {l: 6 - Mo.n[l] for l in comb(P, 2)}
    commun = [l for l in comb(P, 2) if all(l[0] in Mo.vois[v] and l[1] in Mo.vois[v] for v in part)]
    sortie(dict(ajout_non_scelle='deux anneaux fermes par une naissance : construction', constituants_avant_z=N0, anneaux_fermes_avant_z=e0['anneaux_fermes'],
                anneaux_fermes_par_naissance_avant_z={str(k): v for k, v in sorted(k_avant.items())}, voisins_nes_de_z=len(nb), anneaux_fermes_par_z=len(nb) - 4,
                partenaires_lies_entre_eux=(len(part) == 2 and part[1] in Mo.vois[part[0]]),
                charges_des_liens_entre_parents_avant={'%d-%d' % l: c for l, c in avant.items()}, charges_des_liens_entre_parents_apres={'%d-%d' % l: c for l, c in apres.items()},
                lien_commun_aux_deux_triples=['%d-%d' % l for l in commun], sa_charge_avant_et_apres=[(avant[l], apres[l]) for l in commun],
                charges_des_liens_de_z_aux_parents=sorted(6 - Mo.n[(p, iz)] for p in P), charges_des_liens_de_z_aux_partenaires=sorted(6 - Mo.n[(v, iz)] for v in part),
                naissances_controlees=Mo.naiss_b, exceptions_a_T45_b=Mo.exc_b, naissances_hors_structure=Mo.exc_struct,
                constituants_dont_la_somme_des_charges_n_est_pas_12=e1['constituants_dont_la_somme_des_charges_n_est_pas_12'], liens=e1['liens'], liens_attendus=e1['liens_attendus'],
                cellules_de_surface=e1['cellules_de_surface'], surface_attendue=e1['surface_attendue'], spectre_apres=e1['spectre'], liens_dans_moins_de_trois_cellules=e1['liens_hors_surface']))

def partie_hasard(n, s0, B):
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Mo = Monde(cap=B + 16, exact=True); par = {}; doubles = []; pires = 0; hausses = 0
        for e in E: Mo.nait(e, 0)
        for b in range(1, B + 1):
            cands = []
            for z, cells in Mo.libre.items():
                if z not in par: par[z] = tuple(v for v in porte(frozenset(Mo.L[a] for a in next(iter(cells))) | {z}, z) if v != z)
                if all(v in Mo.idx for v in par[z]): cands.append(z)
            z = rng.choice(sorted(cands)); P = sorted(Mo.idx[v] for v in par.pop(z)); avant = {l: Mo.n[l] for l in comb(P, 2)}
            nb = Mo.nait(z, b)
            if len(nb) - 4 == 2: doubles.append(b)
            hausses += sum(1 for l in comb(P, 2) if Mo.n[l] < avant[l])           # liens dont la charge monte a cette naissance
            if b % 100 == 0 or b == B: pires += Mo.etat(b)['constituants_dont_la_somme_des_charges_n_est_pas_12']
        e = Mo.etat(B)
        sortie(dict(ajout_non_scelle='ensemble clos par ascendance tire au hasard', graine=graine, naissances=B, N=e['N'], naissances_controlees=Mo.naiss_b, exceptions_a_T45_b=Mo.exc_b,
                    naissances_hors_structure=Mo.exc_struct, anneaux_fermes_par_naissance={str(k): v for k, v in sorted(Mo.k_par_naissance.items())}, naissances_qui_ferment_deux_anneaux=len(doubles),
                    premieres=doubles[:5], liens_dont_la_charge_monte=hausses, somme_12_en_defaut_aux_reperes=pires, liens=e['liens'], liens_attendus=e['liens_attendus'],
                    cellules_de_surface=e['cellules_de_surface'], surface_attendue=e['surface_attendue'], liens_dans_moins_de_trois_cellules=e['liens_hors_surface'],
                    plus_grande_charge=max(int(c) for c in e['spectre']), plus_petite_charge=e['plus_petite_charge'], part_charge_negative_ou_nulle=e['part_charge_negative_ou_nulle'],
                    charge_moyenne=e['charge_moyenne'], chiffres_de_la_plus_grande_hauteur=len(str(max(sum(x) for x in Mo.L))), duree_s=round(time.time() - t0, 1)))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'construit': partie_construit()
    elif a[0] == 'hasard': partie_hasard(int(a[1]), int(a[2]), int(a[3]))
