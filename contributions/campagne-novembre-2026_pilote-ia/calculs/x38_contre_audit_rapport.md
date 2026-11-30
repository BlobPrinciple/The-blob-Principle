# X-38 — Contre-audit indépendant

## Verdict

Lemmes A, B, C, (C1), T35, T36 (a), T37 à T40 : aucun pas faux, sous (K1) à (K4).
Tous les nombres contrôlés sont retrouvés, 19/144 compris.
Quatre phrases sont fausses ; « rang 3 seul » et la lecture temporelle de T38 vont au-delà du démontré.

## Ce qui est faux

1. **§398, §400, T41** : « succession des naissances croissante pour le temps de tout observateur ». T38 compare x à ses parents relatifs à la racine choisie, non à sa mère réelle. Contre-exemple exact (`obs.out`) : réalisation de T35, mère (1, 1, −1, 1, 1), fille (0, 2, −1, 2, 2) ; hauteurs 3 puis 5 vues de R, 5 puis 3 vues d'une tuile à deux pas. 842 inversions (400 tuiles, 379 paires). Mère et fille sont liées : leur ordre dépend de l'observateur, comme le carnet le dit.
2. **§390, point 9** : « avant ses quatre parents ». Le programme compte « avant un parent au moins » ; avant les quatre : 0 sur 38 100.
3. **T33**, « figure unique à chaque étape » : faux à la génération 1 ; q = −p (boule complémentaire) a le produit −1, Gram de rang 1. La preuve ne traite que k ≥ 3. Sans effet ensuite.
4. **§396, P3 (b)** « complet à toutes les générations » : la génération 3 ne peut pas l'être (deux places, quatre mères).

## Ce qui est troué

5. **T35** : « leurs faits, qui sont (K1) et (K2) » n'est pas montré ; le compte de T27 passe par l'argument barycentrique de T22, écrit dans l'image de (C7). La réduction n'est pas faite.
6. **§392** « à partir de (K1) seul » contredit l'étiquette du lemme C ; **T36 (a)**, « sous (K1) », emploie aussi (K2).
7. **Lemme C** : « et ainsi de suite » cache une double application de l'énoncé intermédiaire (P vide, puis P = {p₁}). Juste, à écrire.

## Ce qui est présenté trop fort

8. **T36, §398, §400** : « le rang 3 est le seul où il y a fermetures sans chevauchement ». Sous (H1) et (F), au rang ≥ 4 rien ne naît après le tétraèdre (T34) : N = 4, une fermeture, aucun chevauchement. T36 (c) suppose une tuile de r + 2 constituants que la chaîne n'atteint jamais. La fermeture y bloque les quatre porteurs ; §398 écrit « rien n'est fixé ».
9. **(H3) tronquée.** La suite (13 novembre) met un « effondrement » avant la « remise en route » de la mitose. T35 fait reprendre les porteurs dès la génération 4. S'en servir pour choisir le rang excède ce qu'elle dit.
10. **§398** « N reste aux trois quarts de 2^g » : maximum atteignable, non un fait (blocage 19/144 à la génération 4 si l'on choisit dans l'ordre).
11. **§390, §400, §401** : « deux lectures du pilote » ; il y en a trois, (G) compris, dont dépend T35. « Deux énoncés de manuel » oublie (K3), (K4) et le point 5.
12. **T41** : « le contact est conservé par O(4,1) » est imprécis (groupe de Lie O(4,2)/{±1} ; O(4,1) envoie sphères sur sphères). Le reste de T41 est classique et juste. §397 : « nés » désigne des constituants de A.
13. **Écarts non déclarés avec la prédiction** : l'ajout « pour tout observateur attaché à une tuile » ; T36 (c) compté en naissances (4ᵉ, 3ᵉ) au lieu des pas scellés (5ᵉ, 4ᵉ).

## Mes calculs

Code neuf : `x38_contre_audit/ca_x38.py` ; relance : `lancer.sh`.

| Point | Obtenu | Retrouvé |
|---|---|---|
| P1, P2 | 0, 1, 6, 28, 120, 496 liens ; signatures ; 4 places, 9 appariements ; e₀ et son retourné ; dimension r − 2 | oui |
| 19/144 | exact ; 18 ordres sur 24 ; simulation 526/4 000 | oui |
| P3 (a) | 100 tirages (g = 10), 20 (g = 12), 30 adverses : N exact, aucun blocage, plancher respecté | oui |
| P3 (b), (d) | 50 tirages (g = 10) : complet dès g = 4 ; 10,1 % nées avant un parent ; aucune cellule sans côté né | oui |
| P4 | 30 tirages (g = 11) : N = 2^g, trois voisins, aucun lien hors parenté | oui |
| P5, T36 (c) | 79/81, −37/27, −1/4 ; p(1/4) = 9/32, p′ ≤ −1 | oui |
| P6, P7 | 60 tuiles sur 60 ; 2 355 cellules, 636 tuiles | oui |
| P8 | 29 140 paires, écart 2 : 40 fois ; 2 000 marches : 0 exception | oui |
| P9, P10 | 3 250 sur 3 250 ; 820 cousins | oui |
| P11 | H, m, tuiles jusqu'à d = 9 | oui |
| P12, P13 | 19 380 murs, 0 désaccord ; 5 542 785 paires, maximum −1 | oui |
| §397 | fermetures 10 à 15 210 ; 328 080 constituants | oui |
| Lean | rejoué : codes 0, huit énoncés faussés rejetés | oui |

## Ce que je n'ai pas contrôlé

L'heure et le commit (git interdit) ; le SHA-256 est retrouvé. Les liens de P3 (a) ; P11 à d = 10 ; P6 sur 300 tuiles ; P3 (b) à g = 11 ; P4 à g = 13. Les valeurs 2,474 et 1,8832 à la source ; les numéros de Humphreys ; les noyaux Lean indépendants. P8, P9 et §397 emploient chez moi (C1), contrôlé à part par parcours en largeur (P12) et, sans (C1), par le lemme A sur 15 000 constituants profonds.
