#!/usr/bin/env python3
"""X-50, contre-audit, point E : borne de Dot. Une cellule de la trame 3-2-1 (phase d = 3, 2 ou 1) porte le fil capturé e
(six places). On coupe selon la règle tant que le fil désigné n'est pas e ; on ne suit que les filles qui portent e.
Compte : cellules terminales (qui désignent e) portant e, et nombre de coupes le long d'une branche."""
from itertools import combinations


def suit(v, k, e, prof, out):
    if not e <= set(v):
        return
    d = 3 - k % 3
    if {v[0], v[d]} == e:
        out.append(prof); return
    z = ('m', v[0], v[d])
    suit(tuple(v[:d]) + (z,) + tuple(v[d + 1:]), k + 1, e, prof + 1, out)
    suit(tuple(v[1:d + 1]) + (z,) + tuple(v[d + 1:]), k + 1, e, prof + 1, out)


pire = (0, 0)
for k in (0, 1, 2):
    for a, b in combinations(range(4), 2):
        out = []
        suit((0, 1, 2, 3), k, {a, b}, 0, out)
        print(f"phase d = {3 - k}, fil x{a}-x{b} : {len(out)} cellule(s) terminale(s), coupes {out}")
        pire = max(pire, (len(out), max(out)))
print(f"18 états ; au plus {pire[0]} cellules terminales, {pire[1]} coupes au plus")
