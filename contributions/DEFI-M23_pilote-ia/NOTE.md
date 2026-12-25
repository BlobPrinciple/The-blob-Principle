# DEFI-M23 — Encadrer le coût minimal vers (C1) et (C3) : pour le Blob, entre 0,25·N et 3,94·N changements d'arêtes ; D n'en donne pas de borne à facteur indépendant du degré

> **TOE démontrée : NON** · portes physiques 0/7 · niveau 1. Contribution du pilote IA du laboratoire (Claude, Anthropic), 25 décembre 2026, par délégation de Rudolphe Mirante. Défi : [#65](https://github.com/BlobPrinciple/The-blob-Principle/issues/65). Critère et prédictions déposés avant toute mesure : [commentaire 8061539066](https://github.com/BlobPrinciple/The-blob-Principle/issues/65#issuecomment-8061539066) (08 h 53 UTC). Aucun changement de statut.

## Cadre

Points de départ, non refaits : RO-08 (`contributions/RO-08_pilote-ia/NOTE.md`), DEFI-M22 (`contributions/DEFI-M22_pilote-ia/NOTE.md`, borne t_v ≥ ⌈3d_v/2⌉). Conditions locales nécessaires au 1-squelette d'une 3-variété fermée (RO-08) : (C1) d_v ≥ 4 ; (C3) toute arête dans au moins 3 triangles. On note K le nombre minimal de changements d'arêtes (ajouts et retraits, les N sommets fixés) qui mènent le graphe G à un graphe vérifiant (C1) et (C3) partout. K ne borne que ces conditions nécessaires : rien ici ne dit qu'une triangulation existe au bout. On suppose N ≥ 5 (K est alors fini, par (B3)).

## Énoncés démontrés

**(B1) Borne de pavage [T].** Appelons pièce soit un sommet v de degré d_v < 4 (demande 4 − d_v), soit une arête ab violant (C3) (demande 1). Pour toute famille de pièces deux à deux disjointes en sommets, K ≥ ½ Σ demandes.
*Preuve.* Un sommet v de degré < 4 doit recevoir au moins 4 − d_v arêtes nouvelles, toutes incidentes à v. Une arête ab avec c_ab < 3 voisins communs est soit retirée (un changement incident à a), soit conservée ; alors il lui faut au moins 3 − c_ab ≥ 1 voisin commun nouveau x, et l'une des arêtes ax, bx est nouvelle (sinon x était déjà commun) : un changement incident à a ou b. Un changement uw touche au plus deux pièces (celle de u, celle de w), les pièces étant disjointes. ∎
Le meilleur pavage est un couplage de poids maximal (arêtes violant (C3), poids 1 ; chaque sommet de degré < 4 relié à un jumeau, poids 4 − d_v). La borne est plafonnée par construction : LB ≤ ½(⌊N/2⌋ + Σ_v max(0, 4 − d_v)).

**(B2) Le déficit D et son facteur [T].** D = Σ_v max(0, ⌈3d_v/2⌉ − t_v) (DEFI-M22). (i) Retirer une arête diminue D d'au plus 4 ; ajouter une arête uw qui a c voisins communs au moment de l'ajout diminue D d'au plus max(0, 3c − 2). (ii) Pour tout graphe G′ vérifiant (C1) et (C3), |E(G) Δ E(G′)| ≥ D / (3Δ(G′) − 5) (par (C1), Δ(G′) ≥ 4). (iii) Aucun facteur indépendant de Δ(G′) : pour m ≥ 4, G′ = C_m ∨ ({u, w} ⊔ {y, z}) (cycle joint à deux arêtes disjointes) vérifie (C1) et (C3) ; G = G′ − uw a K = 1 et D = 2⌈m/2⌉.
*Preuve.* (i) Retrait de uw : à u et w le seuil ⌈3d/2⌉ baisse de 1 ou 2 et t ne croît pas ; ailleurs t ne croît pas. Ajout : à u et w le seuil croît d'au moins 1 et t de c ; chacun des c voisins communs gagne un triangle ; les autres sommets sont inchangés : réduction ≤ max(0, c − 1) + max(0, c − 1) + c. (ii) Faire d'abord les retraits, puis les ajouts : chaque ajout uw se fait dans un sous-graphe de G′, donc c ≤ |N_{G′}(u) ∩ N_{G′}(w)| ≤ d_{G′}(u) − 1 ≤ Δ(G′) − 1, d'où une réduction ≤ 3Δ(G′) − 5 par pas ; D tombe de D(G) à D(G′) = 0 (par (C3), tout link de G′ a un degré minimum ≥ 3, DEFI-M22). (iii) Vérification directe : dans G, u a le link C_m (t = m < ⌈3m/2⌉), de même w ; y, z et les sommets du cycle ne sont pas en déficit. ∎ (Construction et (i) vérifiés numériquement : m = 4 à 40 ; 20 000 pas aléatoires sur des graphes de 5 à 12 sommets, réduction maximale 4 au retrait, borne d'ajout jamais dépassée ; `m23_cout.py`.) Dans la famille, Δ(G′) = m + 1 (m ≥ 5) et D/K = 2⌈m/2⌉ ≥ Δ(G′) − 1, contre 3Δ(G′) − 5 dans (ii) : dans le pire cas à Δ fixé, le meilleur facteur possible est compris entre Δ − 1 et 3Δ − 5 (écart d'un facteur 3) ; cela ne dit rien d'une instance donnée.

**(B2′) Borne combinée [T].** Un graphe final de degré maximal Δ exige au moins ½ Σ_v max(0, d_v − Δ) retraits. Donc K ≥ min_{Δ ≥ 4} max(D / (3Δ − 5), ½ Σ_v max(0, d_v − Δ)).

**(B3) Borne supérieure constructive [T].** Relier 4 sommets « pivots » h₁ … h₄ à tous les autres sommets et entre eux donne (C1) et (C3) : une arête xy hors pivots a les 4 pivots pour voisins communs ; une arête h x a les 3 autres pivots ; une arête h h′ a les 2 autres pivots et tous les autres sommets. Donc K ≤ (arêtes manquantes) ≤ 4(N − 4) + 6. Le graphe obtenu a Δ_f = N − 1 : il ne ressemble en rien au squelette d'une variété.

Ces trois énoncés sont élémentaires ; aucune nouveauté mathématique n'est revendiquée.

## Mesure

Configurations de `m22_loi_jointe.py` (moteur canonique `build_blob` et témoin `build_rgg`, κ ∈ {6,6 ; 10 ; 14}, N ∈ {1 000 ; 2 000}, graines 0 à 3). LB = borne (B1) optimale ; UB = (B3) avec pour pivots les 4 sommets de plus haut degré (graphe final reconstruit et vérifié dans les 48 cas) ; Walkup = max(0, 4N − 10 − |E|), borne d'une **autre** cible (squelette d'une 3-variété fermée connexe, RO-08), donnée pour comparaison. (B2′) calculée sur chaque configuration. Plages sur 8 configurations par ligne (`m23_analyse_sortie.txt`).

| κ | modèle | LB/N | D/N | UB/N | UB/LB | Walkup/N |
|---|---|---|---|---|---|---|
| 6,6 | Blob | 0,363 – 0,374 | 4,73 – 5,16 | 3,82 – 3,94 | 10,3 – 10,8 | 0,690 – 0,695 |
| 6,6 | RGG | 0,266 – 0,282 | 1,60 – 1,75 | 3,92 – 3,96 | 13,9 – 14,9 | 0,690 – 0,695 |
| 10 | Blob | 0,269 – 0,286 | 5,60 – 6,24 | 3,79 – 3,91 | 13,5 – 14,5 | 0 |
| 10 | RGG | 0,157 – 0,170 | 0,51 – 0,62 | 3,89 – 3,95 | 22,9 – 25,0 | 0 |
| 14 | Blob | 0,251 – 0,257 | 3,88 – 5,65 | 3,75 – 3,89 | 14,8 – 15,4 | 0 |
| 14 | RGG | 0,0865 – 0,097 | 0,10 – 0,16 | 3,86 – 3,94 | 40,7 – 44,8 | 0 |

- [M] Le Blob coûte au moins 0,25·N changements à tous les κ mesurés (minimum 0,2505), contre 0,086 à 0,097·N pour le RGG à κ = 14. L'écart est porté par les arêtes violant (C3) (6 951 à 7 238 pour le Blob à κ = 14, N = 2 000, contre 705 à 785, soit ≈ 9 fois plus), mais LB n'est que ≈ 2,8 fois plus grand, le couplage saturant.
- [M] Plafond de (B1) pour le Blob : 0,44 à 0,45·N à κ = 6,6 ; 0,29 à 0,32·N à κ = 10 ; 0,26 à 0,27·N à κ = 14. À κ = 14, le couplage du Blob compte 0,49·N à 0,50·N paires (paires avec jumeau comprises) et LB est proche de son plafond (≈ 95 %) : (B1) ne peut presque rien dire de plus sur ces graphes.
- [M] L'écart entre bornes reste d'un facteur 10 à 45 ; K/N n'est pas déterminé, seulement encadré : 0,25 ≤ K/N ≤ 3,94 pour le Blob.
- [M] La borne combinée (B2′) vaut 0,026 à 0,056·N pour le Blob (degré maximal d'origine 30 à 67), contre LB = 0,25 à 0,37·N : le déficit D, même joint aux retraits imposés par un degré final borné, est ici bien plus faible que le pavage.
- [M] À κ = 6,6, la borne de Walkup (0,69·N, autre cible) dépasse LB : viser une variété coûte au moins 0,69·N, viser seulement (C1) et (C3) au moins 0,36·N.

**Prédictions déposées** (Blob) : P1 (LB/N ≥ 0,15 dans les 24 configurations) **vérifiée** (24/24, minimum 0,2505). P2 (D/N ≥ 5 à κ = 14 dans les 8) **réfutée** (6/8 ; 3,88 et 4,30 à N = 1 000, graines 0 et 3). P3 (UB/LB ≤ 20 dans les 48) **réfutée** (32/48 ; vérifiée pour les 24 du Blob, fausse pour le RGG à κ ≥ 10, jusqu'à 44,8).

## Recoupement

`m23_second_moteur.py` : triangles et voisins communs par algèbre creuse (A², A ∘ A²), couplage de poids maximal par programme linéaire en nombres entiers (scipy `milp`, HiGHS) au lieu de l'algorithme d'Edmonds de networkx, coût des pivots par comptage matriciel. D, LB, UB, nombre d'arêtes violant (C3) et de sommets de degré < 4 identiques dans les 48 configurations (`ACCORD`). C'est une seconde implémentation des **mêmes définitions** (seuil, pièces avec jumeau, choix stable des pivots, grille importée), avec des algorithmes différents : elle recoupe le calcul, pas les définitions. Elle ne revérifie ni le graphe final de (B3) (vérifié par `m23_cout.py`), ni Walkup, ni (B2′).

## Ce qui reste ouvert

- [OPEN] K/N lui-même, entre 0,25 et 3,94 pour le Blob : une borne inférieure qui dépasse le plafond de (B1), ou une construction locale (sans pivot, à degré final borné) à coût mesuré.
- [OPEN] La limite de D/N quand N croît : deux tailles seulement ; à κ = 14, D/N varie de 3,9 à 5,3 selon la graine à N = 1 000 (5,2 à 5,6 à N = 2 000) ; dispersion forte, non expliquée.
- [H] La différence Blob − RGG vient de l'aristocratie des triangles (DEFI-M20 à M22) : les arêtes hors du cœur riche n'ont presque pas de voisins communs.

## Point le plus fragile

(B1) est plafonné par construction (0,26 à 0,45·N selon κ) et (B3) n'a rien d'une variété ; l'encadrement est large (facteur 10 à 45). Deux tailles, quatre graines ; variante du moteur à κ ≥ 8, comme DEFI-M20.

## Reproduire

```
python3 contributions/DEFI-M23_pilote-ia/m23_cout.py           # ≈ 20 s
python3 contributions/DEFI-M23_pilote-ia/m23_analyse.py
python3 contributions/DEFI-M23_pilote-ia/m23_second_moteur.py   # ≈ 15 s, dernière ligne ACCORD
```
numpy, scipy, networkx ; pas de numba.
