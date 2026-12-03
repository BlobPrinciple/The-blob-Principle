#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-50 — Recalcul indépendant d'un énoncé de Dot (3 décembre 2026) : sous la règle 3-2-1, si l'on interdit
seulement la coupe d'un fil, sa valence ne peut pas dépasser le double de sa valeur de départ.

Dix-huit états : le battement d (3, 2 ou 1) et la place (i, j) du fil dans la cellule ordonnée (x0, x1, x2, x3).
Une cellule dont la règle désigne le fil capturé (places 0 et d) attend : état terminal.
Sinon elle se divise : la fille 1 garde tous les porteurs sauf x_d, la fille 2 tous sauf x0.
Écrit sans le code de Dot, d'après sa description en texte. Lancement : python3 -I x50_valence_du_fil_capture.py
"""
from itertools import combinations


def filles(d, i, j):
    """Rend la liste des états (d', i', j') des filles qui portent encore le fil, ou None si terminal."""
    if {i, j} == {0, d}:
        return None
    d2 = d - 1 if d > 1 else 3
    out = []
    if d not in (i, j):          # fille 1 : (x0, …, x_{d-1}, z, x_{d+1}, …), mêmes places
        out.append((d2, i, j))
    if 0 not in (i, j):          # fille 2 : (x1, …, x_d, z, x_{d+1}, …)
        place = {}
        for k in range(1, d + 1):
            place[k] = k - 1
        for k in range(d + 1, 4):
            place[k] = k
        a, b = sorted((place[i], place[j]))
        out.append((d2, a, b))
    return out


def descendance(etat, profondeur=0):
    f = filles(*etat)
    if f is None:
        return 1, profondeur          # une cellule terminale porte le fil
    total, pmax = 0, profondeur
    for e in f:
        n, p = descendance(e, profondeur + 1)
        total += n
        pmax = max(pmax, p)
    return total, pmax


if __name__ == "__main__":
    print("X-50 — valence d'un fil dont seule la coupe est interdite, règle 3-2-1 : les dix-huit états")
    print("  battement | place du fil | cellules terminales issues de la cellule | coupes avant l'arrêt")
    pire, plus_long = 0, 0
    for d in (3, 2, 1):
        for i, j in combinations(range(4), 2):
            n, p = descendance((d, i, j))
            pire, plus_long = max(pire, n), max(plus_long, p)
            print("  %9d | (%d, %d)       | %40d | %d" % (d, i, j, n, p))
    print("Au plus %d cellules terminales par cellule de départ ; au plus %d coupes avant l'arrêt." % (pire, plus_long))
    print("La valence ne peut donc pas dépasser %d fois sa valeur de départ." % pire)
