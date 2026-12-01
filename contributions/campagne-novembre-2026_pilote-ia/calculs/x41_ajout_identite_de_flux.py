#!/usr/bin/env python3
"""X-41, AJOUT (ecrit apres le scelle) : l'enonce E2 est une identite de comptage, exacte a toute duree, sans regime stationnaire.
Pour tout n >= 3, sur toute fenetre de temps : ("+1" recus par les aretes de valence n) - ("-1" recus par les aretes de valence n + 1)
= variation du nombre d'aretes de valence >= n + 1. Preuve : une arete ne change de valence que d'une unite par mouvement ; elle nait
et meurt a la valence 3 ; la frontiere entre "au plus n" et "au moins n + 1" n'est donc traversee que par ces deux sortes d'evenements.
L'ecart est borne par le nombre d'aretes : l'ecart relatif tend vers 0 avec la duree, quel que soit le moteur.
Verification avec le seul programme scelle : la meme graine rejoue le debut du tour (la marche ne depend pas de sa duree).
 verifie L mu pas graine [alpha b regle]
Claude, 1er decembre 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from x41_moteur_t3 import T3, tour

def au_moins(T):
    h = Counter(len(s) for s in T.aret.values()); m = max(h); c = {}; s = 0
    for n in range(m, 2, -1): s += h.get(n, 0); c[n] = s
    return c, len(T.aret)

if __name__ == '__main__':
    a = sys.argv[1:]; L = int(a[1]); mu = float(a[2]); pas = int(a[3]); g = int(a[4])
    al = float(a[5]) if len(a) > 5 else 0.0; b = float(a[6]) if len(a) > 6 else 0.0; rg = a[7] if len(a) > 7 else 'B'
    T0 = T3(L); tour(T0, mu, pas // 2, g, al, b, rg, mesure=False); c0, n0 = au_moins(T0)
    T1 = T3(L); r = tour(T1, mu, pas, g, al, b, rg); c1, n1 = au_moins(T1)
    cree = {int(k): v for k, v in r['plus_un'].items()}; detr = {int(k): v for k, v in r['moins_un'].items()}
    classes = sorted(set(cree) | set(k - 1 for k in detr)); faux = []
    for n in classes:
        gauche = cree.get(n, 0) - detr.get(n + 1, 0); droite = c1.get(n + 1, 0) - c0.get(n + 1, 0)
        if gauche != droite: faux.append((n, gauche, droite))
    print(json.dumps(dict(partie='identite de flux', L=L, mu=mu, alpha=al, b=b, regle=rg, graine=g, pas=pas, classes_verifiees=len(classes), egalites_exactes=len(classes) - len(faux), fausses=faux[:5],
                          naissances_moins_disparitions=r['naissances_d_aretes'] - r['disparitions_d_aretes'], variation_du_nombre_d_aretes=n1 - n0,
                          plus_grand_ecart_absolu=max(abs(cree.get(n, 0) - detr.get(n + 1, 0)) for n in classes), plus_petit_compte_de_plus_un_parmi_les_classes_a_10000=min([v for v in cree.values() if v >= 10000] or [None])), ensure_ascii=False))
