#!/usr/bin/env python3
# X-53, partie B, contrôle ajouté APRÈS le scellé et après la première passe du contre-audit.
# Le contre-auditeur a relevé que la convergence n'était observée qu'à une échelle (rayon 2) et dans des cartes centrées
# sur le barycentre. Ce programme change le rayon et le centre de la carte. Il ne juge aucune attente du scellé.
# Lancer :  python3 -I x53_regge_echelles.py > x53_regge_echelles.out
#
# Il réutilise les fonctions de x53_regge_trame.py (trame, longueurs sans soustraction, déficits, parts, régions).
# Régions : les cubes de la grille à un cube au moins du bord, pris assez grands pour contenir les huit sortes de cubes
# de la maille (48 cellules), puis les mêmes régions un tour plus tard (384 cellules).

import importlib.util
import os
import sys

import numpy as np

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("rt", os.path.join(_ici, "x53_regge_trame.py"))
rt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rt)

BARYCENTRE = rt.RACINE.sum(axis=0) / 4.0
SOMMET = rt.RACINE[0].astype(float)            # le sommet (0, 0, 0) du tétraèdre de départ
CAS = (
    # nom, géométrie, rayon, centre de la carte (en unités entières), nom du centre
    ("sphère", "sphère", 2.0, BARYCENTRE, "barycentre"),
    ("sphère", "sphère", 1.0, BARYCENTRE, "barycentre"),
    ("sphère", "sphère", 2.0, SOMMET, "sommet (0, 0, 0)"),
    ("hyperbolique", "hyperbolique", 2.0, BARYCENTRE, "barycentre"),
    ("hyperbolique", "hyperbolique", 1.2, BARYCENTRE, "barycentre"),
    ("hyperbolique", "hyperbolique", 2.0, SOMMET, "sommet (0, 0, 0)"),
)


def main():
    print("X-53, partie B — autres rayons, autre centre de carte (contrôle ajouté après le scellé et après le contre-audit)")
    print("Rapport de la courbure estimée à la cible (3/a² pour la sphère, −3/a² pour l'hyperbolique), région par région.")
    print("Distance : du centre de la carte au centre de la région la plus éloignée, en coordonnées de la carte.")
    print()
    print(f"{'géométrie':>13s} {'rayon':>6s} {'centre de la carte':>19s} {'battement':>10s} {'côté':>6s} {'régions':>8s} {'cellules':>9s} "
          f"{'plus petit':>11s} {'moyen':>10s} {'plus grand':>11s} {'écart max':>10s} {'distance':>9s}")
    X = rt.RACINE[None, :, :].copy()
    d = 3
    ecarts = {}
    for niveau in range(1, 19):
        X, d = rt.divise(X, d)
        if niveau not in (15, 18):
            continue
        st = rt.structure(X)
        for nom, geo, rayon, centre, nom_centre in CAS:
            rt.A = rayon
            rt.BARY = centre
            L = rt.longueurs(st, geo, stable=True)
            eps, part, vol = rt.regge(st, L)
            cible = 3 / rayon ** 2 if geo == "sphère" else -3 / rayon ** 2
            for g in range(4, niveau // 3):
                num, nb, par_region, c = rt.regions(X, niveau, g)
                dedans = num >= 0
                rap = (np.bincount(num[dedans], weights=part[dedans], minlength=nb)
                       / np.bincount(num[dedans], weights=vol[dedans], minlength=nb)) / cible
                loin = float(np.sqrt((c ** 2).sum(axis=1)).max())
                e = float(np.abs(rap - 1).max())
                ecarts[(nom, rayon, nom_centre, g, niveau)] = e
                print(f"{nom:>13s} {rayon:6.1f} {nom_centre:>19s} {niveau:10d} {'1/' + str(2 ** g):>6s} {nb:8d} {par_region:9d} "
                      f"{rap.min():11.6f} {rap.mean():10.6f} {rap.max():11.6f} {e:10.2e} {loin:9.3f}")
        sys.stdout.flush()
    print()
    print("Mêmes régions de côté 1/16, du battement 15 (48 cellules) au battement 18 (384 cellules) : rapport des écarts maximaux")
    print("(4 pour une erreur en carré de la maille) :")
    for nom, geo, rayon, centre, nom_centre in CAS:
        r = ecarts[(nom, rayon, nom_centre, 4, 15)] / ecarts[(nom, rayon, nom_centre, 4, 18)]
        print(f"   {nom}, rayon {rayon:g}, carte centrée sur le {nom_centre} : {r:.2f}")
    pire = max(v for (nom, rayon, nc, g, n), v in ecarts.items() if n == 18)
    print(f"Plus grand écart à 1 au battement 18, tous cas confondus : {pire:.2e}")


if __name__ == "__main__":
    main()
