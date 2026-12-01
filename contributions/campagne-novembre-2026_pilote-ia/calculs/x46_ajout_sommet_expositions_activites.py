#!/usr/bin/env python3
"""X-46, ajout après lecture, sans nouveau tour : le test que ChatGPT propose (fil 5, 1er décembre 2026) pour le déplacement du sommet du flux.

Son hypothèse [H], écrite avant ce calcul : le sommet du flux des incidences créées se déplace surtout parce que la distribution des coordinations
(les expositions par classe) continue de se réorganiser, alors que la valence moyenne y est presque insensible ; les activités par classe
(créés divisés par exposition) comptent peu. Son premier calcul, sur deux tours publics de graines différentes (4601 à 2 000 000 de pas, 4631 à 24 millions,
L = 4, mu = 1) : sommets 5,296222 (expositions courtes x activités courtes) ; 5,291885 (courtes x longues) ; 5,335629 (longues x courtes) ;
5,330314 (longues x longues) ; part des expositions +0,03892 ; part des activités −0,00483.

Prédiction du pilote, poussée avec ce programme avant de le lancer : son calcul sur les deux tours est retrouvé au millionième ; sur les moyennes par cellule
(24 graines courtes, 6 graines longues), les expositions portent au moins 70 % du déplacement du sommet dans au moins cinq cellules sur six.
Si les activités dominent dans deux cellules ou plus, son hypothèse tombe pour ces cellules.

Méthode : C_q = E_q x k_q, avec E_q l'exposition de la classe q et k_q = C_q / E_q. Sommet : parabole par la classe du maximum et ses deux voisines
(comme x46_ajout_demi_classe.py). Décomposition symétrique : part des expositions = moyenne de [s(E_long, k) − s(E_court, k)] sur k court et k long ;
part des activités = moyenne de [s(E, k_long) − s(E, k_court)] sur E court et E long. Les deux parts s'additionnent au déplacement total, exactement.

Usage : python3 x46_ajout_sommet_expositions_activites.py x46_table.out x46_longs.out > x46_ajout_sommet_expositions_activites.out
"""
import json, sys
def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]
def sommet(c):
    i = max(range(len(c)), key=lambda k: c[k])
    return 3 + i + 0.5 * (c[i - 1] - c[i + 1]) / (c[i - 1] - 2 * c[i] + c[i + 1])
def profil(D):
    """Expositions (normalisées par relevé et par tour) et activités moyennes d'un ensemble de tours : sommes sur les tours, classes 3 à 12."""
    E = [sum(d["expositions"][i] / d["releves"] for d in D) / len(D) for i in range(10)]
    C = [sum(d["crees"][i] / d["releves"] for d in D) / len(D) for i in range(10)]
    return E, [c / e if e > 0 else 0.0 for c, e in zip(C, E)]
def parts(Ec, kc, El, kl):
    s = {(a, b): sommet([e * k for e, k in zip(E, K)]) for a, E in (("c", Ec), ("l", El)) for b, K in (("c", kc), ("l", kl))}
    pe = 0.5 * ((s[("l", "c")] - s[("c", "c")]) + (s[("l", "l")] - s[("c", "l")])); pk = 0.5 * ((s[("c", "l")] - s[("c", "c")]) + (s[("l", "l")] - s[("l", "c")]))
    return s, pe, pk
tab, lon = lire(sys.argv[1]), lire(sys.argv[2])
a = [d for d in tab if d["L"] == 4 and d["mu"] == 1.0 and d["graine"] == 4601][0]; b = [d for d in lon if d["L"] == 4 and d["mu"] == 1.0 and d["graine"] == 4631 and d["pas"] == 24_000_000][0]
s, pe, pk = parts(*profil([a]), *profil([b]))
print("Les deux tours de ChatGPT (graine 4601 à 2 000 000 de pas ; graine 4631 à 24 millions ; L = 4, mu = 1)")
print(f"  sommets : courtes x courtes {s[('c','c')]:.6f} ; courtes x longues {s[('c','l')]:.6f} ; longues x courtes {s[('l','c')]:.6f} ; longues x longues {s[('l','l')]:.6f}")
print(f"  part des expositions {pe:+.5f} ; part des activités {pk:+.5f} ; déplacement total {s[('l','l')] - s[('c','c')]:+.5f}")
print(f"  ses nombres : 5.296222 ; 5.291885 ; 5.335629 ; 5.330314 ; +0.03892 ; -0.00483 ; +0.03409")
print("\nMoyennes par cellule (24 graines à 2 000 000 de pas ; 6 graines à la durée la plus longue) : déplacement du sommet, long moins court")
print(" L  mu | déplacement | part des expositions | part des activités | part des expositions, en % du déplacement")
n70 = 0
for (L, mu) in [(4, 1.0), (4, 2.0), (5, 1.0), (5, 2.0), (6, 1.0), (6, 2.0)]:
    pl = max(d["pas"] for d in lon if d["L"] == L)
    C = [d for d in tab if d["L"] == L and d["mu"] == mu]; Lg = [d for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == pl]
    s, pe, pk = parts(*profil(C), *profil(Lg)); tot = s[("l", "l")] - s[("c", "c")]; pct = 100 * pe / tot if tot else float("nan"); n70 += (pct >= 70)
    print(f" {L}  {mu:.0f} | {tot:+.5f}    | {pe:+.5f}             | {pk:+.5f}           | {pct:6.1f} %")
print(f"Cellules où les expositions portent au moins 70 % du déplacement : {n70} sur 6. Prédit : au moins 5. -> {'TIENT' if n70 >= 5 else 'TOMBE'}")
print("Réserve : les profils sont des moyennes de tours de graines différentes, non des trajectoires appariées ; à L = 6 la durée longue n'est pas stationnaire.")
