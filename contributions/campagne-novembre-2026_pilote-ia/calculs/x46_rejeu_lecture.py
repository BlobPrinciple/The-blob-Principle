#!/usr/bin/env python3
"""X-46, partie R : lecture du rejeu hors laboratoire des programmes de l'auteur (reconstruits d'après une séance de son Projet, non versés).

Usage : python3 x46_rejeu_lecture.py x46_rejeu_hors_labo_A.out x46_rejeu_hors_labo_B.out [x46_rejeu_hors_labo_ajout.out]

Les cibles sont celles du scellé x46_le_coureur_du_tome_V343_prediction.txt (nombres du tome V343 et de la séance de septembre 2026).
Ce programme ne lance rien : il compare, chiffre à chiffre, les sorties versées aux cibles.
"""
import re, sys, math
R2 = {(4, 1.0): [5.80681, 5.75244, 5.71205], (4, 2.0): [5.64072, 5.60388, 5.59167],
      (5, 1.0): [5.88594, 5.86504, 5.88905], (5, 2.0): [5.80122, 5.78457, 5.78136],
      (6, 1.0): [5.98373, 5.99375, 6.05042], (6, 2.0): [5.90820, 5.86317, 5.88117]}
R3 = [(4, "5.83806"), (4, "5.82956"), (6, "5.92168"), (6, "5.93444")]          # dans l'ordre des commandes : 8 et 24 millions (L = 4), 8 et 20 millions (L = 6)
R1 = {"3.00": {3: (10843166, 88467), 4: (9116311, 0), 5: (7436932, 0), 6: (5303004, 0)}, "1.00": {3: (47090249, 106426)}}
R4 = {"3.00": dict(ajoutes=152999, k2=76436, k3=76563, ouverts=173, median=1870),
      "2.00": dict(ajoutes=290732, ouverts=500, median=3151), "1.00": dict(ajoutes=214598, ouverts=971, median=6831)}

def main():
    A = open(sys.argv[1], encoding="utf-8").read(); B = open(sys.argv[2], encoding="utf-8").read()
    bon = 0; tot = 0
    # R2
    partA = A.split("# R4")[0]; vus = {}; doubles = 0
    for l in partA.splitlines():
        m = re.match(r"^(\d) (\d\.\d\d) (\d+) (\d\.\d{5}) ", l)
        if m:
            cle = (int(m.group(1)), float(m.group(2)), int(m.group(3))); doubles += cle in vus; vus[cle] = m.group(4)
    print("R2 — n_c, 2 000 000 de pas, graines 1, 2, 3 du programme de l'auteur")
    for (L, mu), v in R2.items():
        ligne = []
        for g, cible in enumerate(v, 1):
            lu = vus.get((L, mu, g)); ok = lu == f"{cible:.5f}"; tot += 1; bon += ok; ligne.append(f"{lu}{'' if ok else ' (cible ' + format(cible, '.5f') + ')'}")
        moy = sum(float(vus[(L, mu, g)]) for g in (1, 2, 3)) / 3
        ec = math.sqrt(sum((float(vus[(L, mu, g)]) - moy) ** 2 for g in (1, 2, 3)) / 2)
        print(f"  L = {L}, mu = {mu:.0f} : {' ; '.join(ligne)} | moyenne {moy:.5f} ± {ec / math.sqrt(3):.3f}")
    r2 = (bon, tot)
    # R4
    print("R4 — clic, L = 4, 3 000 000 de pas, graine 1")
    b4 = t4 = 0; vus4 = []
    for bloc in A.split("# R4")[1].split("# hors scellé")[0].split("\n\n"):
        m = re.search(r"mu=(\d\.\d\d)", bloc)
        if not m: continue
        mu = m.group(1); c = R4[mu]; vus4.append(mu)
        lu = dict(ajoutes=int(re.search(r"histoire : (\d+)", bloc).group(1)), k2=int(re.search(r"k=2\(2->3\):(\d+)", bloc).group(1)),
                  k3=int(re.search(r"k=3\(3->2\):(\d+)", bloc).group(1)), ouverts=int(re.search(r"OUVERTS.*: (\d+)", bloc).group(1)),
                  median=int(re.search(r"median=(\d+)", bloc).group(1)), part=re.search(r"soit ([\d.]+)%", bloc).group(1))
        for k, v in c.items(): t4 += 1; b4 += (lu[k] == v)
        print(f"  mu = {mu} : ajoutés {lu['ajoutes']} (2->3 : {lu['k2']} ; 3->2 : {lu['k3']}) ; fermés {lu['part']} % ; ouverts {lu['ouverts']} ; délai médian {lu['median']} | cibles : {c}")
    # R1
    print("R1 — calcification, L = 5, 4 000 000 de pas, graine 1")
    b1 = t1 = 0; vus1 = []
    for bloc in B.split("# R3")[0].split("=== CALCIFICATION")[1:]:
        mu = re.search(r"mu=(\d\.\d\d)", bloc).group(1)
        for l in bloc.splitlines():
            m = re.match(r"^\s+(\d+) \|\s+(\d+) \|\s+(\d+) \|", l)
            if not m: continue
            n, ex, di = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if n in R1[mu]:
                vus1.append((mu, n))
                ce, cd = R1[mu][n]
                if n == 3: t1 += 2; b1 += (ex == ce) + (di == cd)
                else: t1 += 1; b1 += (ex == ce)
                print(f"  mu = {mu}, n = {n} : exposition {ex} (cible {ce}) ; disparitions {di} (cible {cd})")
        autres = sum(int(m.group(3)) for l in bloc.splitlines() for m in [re.match(r"^\s+(\d+) \|\s+(\d+) \|\s+(\d+) \|", l)] if m and int(m.group(1)) > 3)
        expo = sum(int(m.group(2)) for l in bloc.splitlines() for m in [re.match(r"^\s+(\d+) \|\s+(\d+) \|\s+(\d+) \|", l)] if m and int(m.group(1)) > 3)
        print(f"  mu = {mu} : disparitions au-dessus de n = 3 : {autres}, sur {expo} expositions (classes 4 à 11)")
    # R3
    print("R3 — audit de durée, graine 1, mu = 1")
    b3 = t3 = 0; lignes = [l for l in B.split("# R3")[1].splitlines() if re.match(r"^\d \d\.\d\d \d+ ", l)]
    for i, (L, cible) in enumerate(R3):
        t3 += 1
        if i < len(lignes):
            p = lignes[i].split(); ok = int(p[0]) == L and p[3] == cible; b3 += ok; print(f"  L = {p[0]} : {p[3]} (cible {cible}) {'exact' if ok else 'DIFFÉRENT'}")
        else: print(f"  L = {L} : tour non rendu (cible {cible})")
    print(f"\nBilan : R1 {b1}/{t1} entiers exacts ; R2 {r2[0]}/{r2[1]} valeurs exactes à la cinquième décimale ; R3 {b3}/{t3} ; R4 {b4}/{t4} entiers exacts.")
    # Totaux fixés par le scellé (correction après contre-audit : une sortie tronquée ne doit pas pouvoir rendre « R TIENT »).
    complet = (t1, r2[1], t3, t4) == (7, 18, 4, 11)
    # Chaque cible une fois et une seule (second contre-audit : un bloc en double ne doit pas remplacer un bloc manquant).
    distinct = doubles == 0 and sorted(vus4) == sorted(R4) and sorted(vus1) == sorted((mu, n) for mu in R1 for n in R1[mu]) and len(lignes) == len(R3)
    if not distinct: print("SORTIES NON CONFORMES : un bloc manque, ou figure en double.")
    if not complet: print(f"SORTIES INCOMPLÈTES : le scellé demande 7, 18, 4 et 11 cibles ; lues : {t1}, {r2[1]}, {t3}, {t4}.")
    print("R TIENT (rejeu exact)" if complet and distinct and (b1, r2[0], b3, b4) == (7, 18, 4, 11) else "R ne tient pas en entier : voir les lignes ci-dessus")
    if len(sys.argv) > 3:
        C = open(sys.argv[3], encoding="utf-8").read(); v = [float(l.split()[3]) for l in C.splitlines() if re.match(r"^\d \d\.\d\d \d+ ", l)]
        if v:
            tous = [5.93444] + v; m = sum(tous) / len(tous); e = math.sqrt(sum((x - m) ** 2 for x in tous) / (len(tous) - 1))
            print(f"\nAjout après lecture, non scellé — programme de l'auteur, L = 6, mu = 1, 20 000 000 de pas : graine 1 : 5.93444 ; graines 2 à {len(v) + 1} : {' ; '.join(f'{x:.5f}' for x in v)}")
            print(f"  moyenne des {len(tous)} graines : {m:.5f} ; écart type {e:.5f} ; erreur sur la moyenne {e / math.sqrt(len(tous)):.5f}")

if __name__ == "__main__": main()
