#!/usr/bin/env python3
"""X-47, essai libre « poche » : conduite des tours de x47_poche.c.

Usage : python3 x47_conduite_poche.py executable dossier_de_travail sortie.out
Trois bras (local, mélangé, sans bain), départ du germe, relevés par constituant à chaque unité de q sur la seconde moitié du tour.
 L = 4 : graines 48101 à 48104, 40 millions de pas.   L = 5 : graines 48501 et 48502, 100 millions de pas.
Les relevés binaires restent dans le dossier de travail (ils ne sont pas versés : ils se refont avec ces arguments) ; la sortie reçoit une ligne JSON par tour.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
MU, ALPHA, B, LAM, DEP, DEC = 3.0, 0.4, 0.05, 2.0, 0.01, 0.999
BRAS = [("local", LAM, 0), ("melange", LAM, 1), ("sans_bain", 0.0, 0)]
PLAN = [(4, 40_000_000, [48101, 48102, 48103, 48104]), (5, 100_000_000, [48501, 48502])]
def tour(exe, dossier, L, pas, g, nom, lam, mel):
    f = f"{dossier}/poche_L{L}_{nom}_{g}.bin"
    a = [exe, str(L), str(MU), str(pas), str(g), str(ALPHA), str(B), str(lam), str(DEP), str(DEC), str(mel), "0", "0", "10000", "1000000", "693", "500", "-", "7", f, "1"]
    o = json.loads(subprocess.run(a, capture_output=True, text=True, check=True).stdout); o["bras"] = nom; return o
if __name__ == "__main__":
    exe, dossier, sortie = sys.argv[1:4]
    travaux = [(L, pas, g, nom, lam, mel) for L, pas, gs in PLAN for g in gs for nom, lam, mel in BRAS]
    with ThreadPoolExecutor(2) as ex, open(sortie, "w") as out:
        for o in ex.map(lambda z: tour(exe, dossier, *z), travaux):
            out.write(json.dumps(o) + "\n"); out.flush()
