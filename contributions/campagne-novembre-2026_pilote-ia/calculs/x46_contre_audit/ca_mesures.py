#!/usr/bin/env python3
"""X-46, contre-audit indépendant : lecture des tours du contre-auditeur (ca_tours.sh) et comparaison aux tours versés du pilote.

Usage : python3 -I ca_mesures.py ca_tours_s3.out ca_tours_s3b.out ca_tours_d4.out ca_tours_d6.out ../x46_table.out > ca_mesures.out

Deux questions :
 A. S3 par la mesure : le coureur de l'auteur (cyc2, reconstruit hors laboratoire) et le programme du pilote font-ils la même loi de n_c
    au protocole du tome ? Test de Welch et test de permutation sur 24 + 24 graines, par cellule ; écart minimal détectable.
 B. L'effet de la durée, refait sur des graines du contre-auditeur, dans les deux programmes, à (L = 4, mu = 1) et (L = 6, mu = 1).
Valeurs de l'auteur à 20 000 000 de pas, L = 6, mu = 1 (programme de l'auteur reconstruit, hors laboratoire) : graine 1 (rejeu R3) et graines 2 à 7
(ajout du pilote, sortie hors laboratoire lue par le contre-auditeur à la fin de son travail), tapées ci-dessous.
"""
import json, math, random, sys

def moy(v): return sum(v) / len(v)
def ect(v):
    m = moy(v); return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
def welch(a, b):
    va, vb = ect(a) ** 2 / len(a), ect(b) ** 2 / len(b); se = math.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    return moy(a) - moy(b), se, (moy(a) - moy(b)) / se, df
def perm_p(a, b, n=20000, graine=12345):
    rng = random.Random(graine); obs = abs(moy(a) - moy(b)); z = a + b; k = 0
    for _ in range(n):
        rng.shuffle(z)
        if abs(moy(z[:len(a)]) - moy(z[len(a):])) >= obs - 1e-15: k += 1
    return (k + 1) / (n + 1)

def lire_cyc2(f):
    R = []
    for l in open(f, encoding="utf-8"):
        p = l.split()
        if len(p) >= 6 and p[0] == "cyc2": R.append(dict(pas=int(p[1]), L=int(p[2]), mu=float(p[3]), graine=int(p[4]), n_c=float(p[5])))
    return R
def lire_x46(f, prefixe=True):
    R = []
    for l in open(f, encoding="utf-8"):
        l = l.strip()
        if prefixe and l.startswith("x46 "): l = l[4:]
        if l.startswith("{"): R.append(json.loads(l))
    return R

AUTEUR_L6_20M = [5.93444, 5.93460, 5.89402, 5.91458, 5.92815, 5.90447, 5.88807]   # graines 1 à 7
AUTEUR_L4_24M_G1 = 5.82956                                                         # graine 1 (rejeu R3)

def main():
    s3, s3b, d4, d6, tab = sys.argv[1:6]
    C = lire_cyc2(s3) + lire_cyc2(s3b) + lire_cyc2(d4)
    P = lire_x46(d4) + lire_x46(d6)
    T = lire_x46(tab, prefixe=False)
    print("A. S3 PAR LA MESURE — n_c à 2 000 000 de pas, premier cinquième écarté")
    print("   cyc2 = coureur de l'auteur reconstruit, graines 101 à 124 ; pilote = x46_coureur.c, graines 4601 à 4624 (x46_table.out)")
    print(" L mu | cyc2 : n  moyenne   s       | pilote : n moyenne   s       | cyc2 − pilote  σ      t      ddl   p Welch≈  p perm. | écart détectable (80 %, 5 %) | rapport des s")
    for (L, mu) in [(4, 1.0), (4, 2.0), (5, 1.0), (6, 1.0)]:
        a = [d["n_c"] for d in C if d["L"] == L and d["mu"] == mu and d["pas"] == 2_000_000]
        b = [d["n_c"] for d in T if d["L"] == L and d["mu"] == mu]
        if len(a) < 3: print(f" {L} {mu:.0f}  | cyc2 : tours absents"); continue
        dif, se, t, df = welch(a, b)
        pw = math.erfc(abs(t) / math.sqrt(2))   # approximation normale, df > 20
        print(f" {L} {mu:.0f}  | {len(a):2d}  {moy(a):.5f}  {ect(a):.5f} | {len(b):2d}  {moy(b):.5f}  {ect(b):.5f} | {dif:+.5f}   {se:.5f} {t:+.2f}  {df:4.1f}  {pw:.2f}     {perm_p(a, b):.2f}    | {2.8 * se:.4f}                       | {ect(a) / ect(b):.2f}")
    print("   (p perm. : test de permutation sur la différence des moyennes, 20 000 tirages, graine 12345)")

    print("\nB. EFFET DE LA DURÉE, GRAINES DU CONTRE-AUDITEUR")
    def ligne(nom, a, b):
        dif, se, t, df = welch(a, b)
        print(f"   {nom:58s} : 2 M {moy(a):.5f} (s {ect(a):.4f}, n {len(a)}) ; long {moy(b):.5f} (s {ect(b):.4f}, n {len(b)}) ; effet {dif:+.4f} ± {se:.4f} (t {t:+.1f}, ddl {df:.0f})")
    a = [d["n_c"] for d in P if d["L"] == 4 and d["pas"] == 2_000_000]; b = [d["n_c"] for d in P if d["L"] == 4 and d["pas"] == 24_000_000]
    ligne("pilote, L = 4, mu = 1, 2 M (9001-9024) contre 24 M (9001-9006)", a, b)
    n3a = moy([d["N3_moyen"] for d in P if d["L"] == 4 and d["pas"] == 2_000_000]); n3b = moy([d["N3_moyen"] for d in P if d["L"] == 4 and d["pas"] == 24_000_000])
    n3f = moy([d["N3_final"] for d in P if d["L"] == 4 and d["pas"] == 2_000_000])
    print(f"      N3 moyen dans la fenêtre : 2 M {n3a:.1f} ; 24 M {n3b:.1f} ; part {100 * n3a / n3b:.2f} % ; N3 en fin de tour à 2 M : {n3f:.1f} ({100 * n3f / n3b:.2f} %)")
    a = [d["n_c"] for d in C if d["L"] == 4 and d["mu"] == 1.0 and d["pas"] == 2_000_000]; b = [d["n_c"] for d in C if d["L"] == 4 and d["pas"] == 24_000_000] + [AUTEUR_L4_24M_G1]
    ligne("cyc2, L = 4, mu = 1, 2 M (101-124) contre 24 M (1, 101-104)", a, b)
    a = [d["n_c"] for d in P if d["L"] == 6 and d["pas"] == 2_000_000]; b = [d["n_c"] for d in P if d["L"] == 6 and d["pas"] == 20_000_000]
    ligne("pilote, L = 6, mu = 1, 2 M (9001-9012) contre 20 M (9001-9006)", a, b)
    n3a = moy([d["N3_moyen"] for d in P if d["L"] == 6 and d["pas"] == 2_000_000]); n3b = moy([d["N3_moyen"] for d in P if d["L"] == 6 and d["pas"] == 20_000_000])
    n3f = moy([d["N3_final"] for d in P if d["L"] == 6 and d["pas"] == 2_000_000]); n3f20 = moy([d["N3_final"] for d in P if d["L"] == 6 and d["pas"] == 20_000_000])
    print(f"      N3 moyen dans la fenêtre : 2 M {n3a:.1f} ; 20 M {n3b:.1f} ; part {100 * n3a / n3b:.2f} % ; N3 en fin de tour : 2 M {n3f:.1f} ({100 * n3f / n3b:.2f} %), 20 M {n3f20:.1f}")
    a = [d["n_c"] for d in C if d["L"] == 6 and d["mu"] == 1.0 and d["pas"] == 2_000_000]
    ligne("cyc2, L = 6, mu = 1, 2 M (101-124) contre 20 M (graines 1 à 7)", a, AUTEUR_L6_20M)
    pl20 = [d["n_c"] for d in P if d["L"] == 6 and d["pas"] == 20_000_000]
    dif, se, t, df = welch(AUTEUR_L6_20M, pl20)
    print(f"\n   20 M, L = 6, mu = 1 : auteur (7 graines) {moy(AUTEUR_L6_20M):.5f} ± {ect(AUTEUR_L6_20M) / math.sqrt(7):.5f} (s {ect(AUTEUR_L6_20M):.4f}) ;"
          f" pilote, graines du contre-auditeur (6) {moy(pl20):.5f} ± {ect(pl20) / math.sqrt(6):.5f} ; différence {dif:+.4f} ± {se:.4f}")
    a = [d["n_c"] for d in P if d["L"] == 4 and d["pas"] == 24_000_000]; b = [d["n_c"] for d in C if d["L"] == 4 and d["pas"] == 24_000_000] + [AUTEUR_L4_24M_G1]
    dif, se, t, df = welch(b, a)
    print(f"   24 M, L = 4, mu = 1 : auteur (5 graines) {moy(b):.5f} ± {ect(b) / math.sqrt(len(b)):.5f} ; pilote (6 graines du contre-auditeur) {moy(a):.5f} ± {ect(a) / math.sqrt(6):.5f} ; différence {dif:+.4f} ± {se:.4f}")

if __name__ == "__main__": main()
