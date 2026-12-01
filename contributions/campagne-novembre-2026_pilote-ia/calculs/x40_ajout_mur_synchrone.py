#!/usr/bin/env python3
"""X-40, AJOUT NON SCELLE, ecrit apres le premier calcul : T46 est faux tel que scelle (dans 4 des 20 cas, une naissance reste permise a
la generation 5). Ce programme explore toutes les histoires du mur du paroxysme sous la regle synchrone, generation apres generation.
Regle : a chaque generation, les places offertes sont les cotes libres des cellules nees au debut de la generation ; les naissances sont
ajoutees une a une, chacune avec une mere qui est l'un de ses parents et n'a pas encore enfante dans la generation, tant qu'une naissance
permise par le mur existe ; la generation s'arrete quand aucune n'est possible. Tous les deroulements sont suivis (parcours complet).
 tout [gmax]   : depuis K, a, b (generation 3), toutes les histoires jusqu'au gel ou a la generation gmax (12).
Claude, 1er decembre 2026."""
import os, sys, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                   # lance avec python3 -I
from x38_chaine import E, RAC, autre, sortie
from x40_etages import Monde, depart, permis

def monde(nes):
    """Reconstruit le tissu ne dans l'ordre donne (liste de (constituant, generation))."""
    Mo = Monde(cap=96)
    for x, g in nes: Mo.nait(x, g)
    return Mo

def fins_de_generation(nes, g):
    """Tous les etats possibles a la fin de la generation g : ensembles de naissances maximaux, meres distinctes."""
    Mo0 = monde(nes); places = sorted(Mo0.libre); fins = set(); vus = set()
    def suite(ajout, meres):
        cle = (frozenset(ajout), frozenset(meres))
        if cle in vus: return
        vus.add(cle); Mo = monde(nes + [(z, g) for z in ajout]); coups = []
        for z in places:
            if z in Mo.idx: continue
            ok, P = permis(Mo, z)
            if ok:
                for m in P:
                    if m not in meres: coups.append((z, m))
        if not coups: fins.add(frozenset(ajout)); return
        for z, m in coups: suite(ajout + [z], meres | {m})
    suite([], frozenset()); return fins

def partie_tout(gmax):
    t0 = time.time(); base = [(E[1], 0), (E[2], 1), (E[3], 2), (E[4], 2), (E[0], 3), (autre(RAC, E[0]), 3)]
    etats = {(): 1}                                                                  # histoire (suite des ensembles nes par generation) -> multiplicite
    front = [([], base)]; gels = Counter(); lignes = []; vivants_fin = 0
    for g in range(4, gmax + 1):
        suivant = {}; n_gel = 0
        for hist, nes in front:
            fins = fins_de_generation(nes, g)
            for S in fins:
                if not S: gels[(g - 1, len(nes))] += 1; n_gel += 1; continue      # aucune naissance possible : fige depuis la generation precedente
                cle = frozenset(x for x, _ in nes) | S
                if cle not in suivant: suivant[cle] = (hist + [len(S)], nes + [(z, g) for z in sorted(S)])
        lignes.append(dict(generation=g, etats_distincts_en_debut=len(front), histoires_figees_a_cette_generation=n_gel, etats_distincts_en_fin=len(suivant),
                           tailles_en_fin=sorted(Counter(len(n) for _, n in suivant.values()).items())))
        front = list(suivant.values())
        if not front: break
    vivants_fin = len(front)
    sortie(dict(ajout_non_scelle='mur synchrone, toutes les histoires', depart='K, a, b', generations_suivies=[4, gmax], par_generation=lignes,
                gels={('generation %d, %d constituants' % k): v for k, v in sorted(gels.items())}, etats_encore_vivants_a_la_fin=vivants_fin,
                tailles_des_etats_vivants=sorted(Counter(len(n) for _, n in front).items()), exemple_d_histoire_vivante=(front[0][0] if front else None), duree_s=round(time.time() - t0, 1)))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'tout': partie_tout(int(a[1]) if len(a) > 1 else 12)
