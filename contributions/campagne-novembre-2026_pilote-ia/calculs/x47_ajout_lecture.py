#!/usr/bin/env python3
"""X-47 : nombres dérivés cités dans le carnet, à partir des sorties de production (aucun nouveau tour).

Pour chaque taille et chaque bras : arêtes N1 = N0 + N3 (variété fermée), voisins par constituant 2·N1/N0, part des paires de constituants qui sont liées,
part des arêtes de valence >= 7, bain par arête, nombre moyen de pas entre deux changements de valence d'une même arête, soit N1/(9·activité) : chaque
mouvement accepté change de 1 la valence de neuf arêtes ; rapport local / mélangé par famille de départs et par moitié de la fenêtre mesurée ;
survie des amas (fenêtres de X47-PR2) et demi-vie lue sur la courbe ; comparaison des deux tailles à nombre égal de changements par arête.

Usage : python3 x47_ajout_lecture.py production_L4.out production_L5.out [production2_L6.out] production2_L4.out production2_L5.out > x47_ajout_lecture.out
"""
import json, sys
import numpy as np
T = [json.loads(l) for f in sys.argv[1:] for l in open(f, encoding="utf-8") if l.startswith("{")]
P1 = {}; P2 = {}
for d in T:
    k = (d["L"], d["bras"], d["graine"]); P1.setdefault(k, d)
    if "fenetres" in d: P2[k] = d
BRAS = ["local", "melange", "sans_bain"]; tailles = sorted({k[0] for k in P1})
def moy(L, bras, f): return float(np.mean([f(P1[k]) for k in sorted(P1) if k[0] == L and k[1] == bras]))
print("1. LE TISSU, par taille et par bras (seconde moitié des chaînes)")
print(" L  bras      |    N3     |   N1    | voisins par constituant | part des paires liées | part des arêtes de valence >= 7 | bain total | bain par arête | activité | pas entre deux changements de valence d'une arête")
TAU = {}
for L in tailles:
    N0 = L ** 3
    for b in BRAS:
        n3 = moy(L, b, lambda d: np.mean(d["series"]["N3"])); n1 = N0 + n3; f7 = moy(L, b, lambda d: np.mean(d["series"]["f7plus"]))
        bt = moy(L, b, lambda d: np.mean(d["series"]["bain_total"])); act = moy(L, b, lambda d: np.mean(d["series"]["activite"])); tau = n1 / (9 * act); TAU[(L, b)] = tau
        print(f" {L}  {b:9s} | {n3:9.1f} | {n1:7.1f} | {2 * n1 / N0:23.1f} | {n1 / (N0 * (N0 - 1) / 2):21.3f} | {f7:31.4f} | {bt:10.1f} | {bt / n1:14.3f} | {act:8.4f} | {tau:10.0f}")
print("\n2. RAPPORT N3 LOCAL / N3 MÉLANGÉ, par famille de départs et par moitié de la fenêtre mesurée")
for L in tailles:
    def n3(b, graines, moitie):
        v = []
        for g in graines:
            s = P1[(L, b, g)]["series"]["N3"]; h = len(s) // 2; v.append(np.mean(s[:h] if moitie == 0 else s[h:] if moitie == 1 else s))
        return float(np.mean(v))
    G1, G2 = [4701, 4702, 4703, 4704], [4705, 4706, 4707, 4708]
    print(f" L = {L} : départs du germe {n3('local', G1, 2) / n3('melange', G1, 2):.4f} ; départs d'un tour sans bain {n3('local', G2, 2) / n3('melange', G2, 2):.4f} ; "
          f"troisième quart des chaînes {n3('local', G1 + G2, 0) / n3('melange', G1 + G2, 0):.4f} ; dernier quart {n3('local', G1 + G2, 1) / n3('melange', G1 + G2, 1):.4f}")
print("\n3. SURVIE DES AMAS (fenêtres de X47-PR2 ; seuils 11, 11, 9) : part des naissances encore suivies après k intervalles de 100 pas")
COURBE = {}
for L in sorted({k[0] for k in P2}):
    for b in BRAS:
        ch = [P2[k] for k in sorted(P2) if k[0] == L and k[1] == b]
        if len(ch) != 8: continue
        nb = sum(sum(d["fenetres"]["naissances"]) for d in ch); c = np.sum([d["fenetres"]["presents_apres"] for d in ch], axis=0) / nb; c = [1.0] + list(c); COURBE[(L, b)] = c
        i = next((k for k in range(1, 11) if c[k] < 0.5), None)
        demi = (i - 1 + (c[i - 1] - 0.5) / (c[i - 1] - c[i])) * 100 if i else float("nan")
        print(f" L = {L}, {b:9s} : {' '.join('%.3f' % x for x in c[1:])} | demi-vie lue : {'%.0f pas' % demi if i else 'au-delà de 1 000 pas'} ; en changements de valence par arête : {demi / TAU[(L, b)] if i else float('nan'):.3f}")
print("\n4. LES DEUX TAILLES À NOMBRE ÉGAL DE CHANGEMENTS PAR ARÊTE [descriptif]")
ls = sorted({k[0] for k in COURBE})
for b in BRAS:
    for La, Lb in zip(ls, ls[1:]):
        if (La, b) in COURBE and (Lb, b) in COURBE:
            x = 10 * TAU[(La, b)] / TAU[(Lb, b)]; c = COURBE[(La, b)]; i = int(x); v = c[i] + (x - i) * (c[i + 1] - c[i]) if i < 10 else c[10]
            print(f" {b:9s} : 1 000 pas à L = {Lb} valent {100 * x:.0f} pas à L = {La} en changements par arête ; survie à L = {La} après {100 * x:.0f} pas : {v:.3f} ; survie à L = {Lb} après 1 000 pas : {COURBE[(Lb, b)][10]:.3f}")
