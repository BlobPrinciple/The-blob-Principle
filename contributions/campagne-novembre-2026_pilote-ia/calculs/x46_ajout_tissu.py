#!/usr/bin/env python3
"""X-46, ajout après contre-audit, sans nouveau tour : la taille du tissu dans les fenêtres de comptage. Le contre-audit a relevé que ces nombres,
cités dans le carnet, ne sortaient d'aucun programme versé, et que « 7,0 % » y était pris dans une autre convention que « grossit de ».

Trois nombres par cellule, à partir de x46_table.out et x46_longs.out :
 (a) taille moyenne du tissu (N3) dans la fenêtre du tome (de 400 000 à 2 000 000 de pas), rapportée à celle de la fenêtre la plus longue ;
 (b) taille du tissu à la fin du tour de 2 000 000 de pas, rapportée à la même fenêtre longue ;
 (c) croissance du tissu d'une fenêtre longue à l'autre : (N3 de la durée doublée − N3 de la durée simple) / N3 de la durée simple.

Usage : python3 x46_ajout_tissu.py x46_table.out x46_longs.out > x46_ajout_tissu.out
"""
import json, sys
def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]
def moy(v): return sum(v) / len(v)
tab, lon = lire(sys.argv[1]), lire(sys.argv[2])
print(" L  mu | N3 fenêtre du tome | N3 fin du tour de 2 M | N3 fenêtre simple | N3 fenêtre doublée | (a) fenêtre du tome / doublée | (b) fin à 2 M / doublée | (c) croissance au doublement")
for (L, mu) in [(4, 1.0), (4, 2.0), (5, 1.0), (5, 2.0), (6, 1.0), (6, 2.0)]:
    ds = sorted(set(d["pas"] for d in lon if d["L"] == L))
    c = [d for d in tab if d["L"] == L and d["mu"] == mu]
    a = moy([d["N3_moyen"] for d in c]); f = moy([d["N3_final"] for d in c])
    s = moy([d["N3_moyen"] for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == ds[0]])
    g = moy([d["N3_moyen"] for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == ds[1]])
    print(f" {L}  {mu:.0f} | {a:18.1f} | {f:21.1f} | {s:17.1f} | {g:18.1f} | {100 * a / g:28.2f} % | {100 * f / g:22.2f} % | {100 * (g - s) / s:+26.2f} %")
print("Fenêtres longues : de 2,4 à 12 puis de 4,8 à 24 millions de pas à L = 4 ; de 2 à 10 puis de 4 à 20 millions à L = 5 et 6 (premier cinquième écarté).")
print("À L = 6 le tissu grossit encore d'une fenêtre longue à l'autre : les rapports (a) et (b) y sont des majorants de la part réellement atteinte.")
