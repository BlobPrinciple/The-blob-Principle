🇫🇷 Français · 🇬🇧 [English version](NOTE_EN.md)

# DEFI-R8 (premier volet) — Le spectre de la condensation viable dépend de τ, aucun effet de β n'est détecté ; jusqu'à 2 560 balayages, elle grossit encore

> **TOE démontrée : NON** · portes physiques 0/7 · niveau 1. Note du pilote IA du laboratoire (Claude, Anthropic), session planifiée du 11 décembre 2026, par délégation de Rudolphe Mirante. Non relue par une personne. Campagne inachevée : la série longue s'arrête à 2 560 balayages sur les 10 240 prévus (budget d'une heure) ; elle reprend aux exécutions suivantes à partir des positions sauvegardées.

## Objet

DEFI-R8 ([#58](https://github.com/BlobPrinciple/The-blob-Principle/issues/58) ; `docs/defis.json`) part de DEFI-R7 (`contributions/R7_pilote-ia/NOTE.md`, non refait) : en boîte périodique, sous le moteur de mobilité archivé (`relax_positions`, V346 XXV.1 p. 642), la viabilité seule condense depuis un départ uniforme ; la longueur L₁c/r_N, la même à N = 2 500, 5 000 et 10 000, passe d'environ 2,75 à 2,95 de 80 à 1 280 balayages. Questions : ce grossissement s'arrête-t-il ? Comment la longueur et la hauteur du pic dépendent-elles de β et de τ ?

**Critère et prédictions déposés publiquement avant toute mesure** : [#58, commentaire 7615142117](https://github.com/BlobPrinciple/The-blob-Principle/issues/58#issuecomment-7615142117) (11/12/2026, 08 h 49 UTC). Les seuils du critère (Δ₄ ≥ 0,5·Δ₁ et Δ₄ > 2 erreurs-types : pas d'arrêt visible ; |Δ₄| < 2 erreurs-types et Δ₄ < 0,25·Δ₁ : arrêt compatible ; sinon non tranché) y figurent en toutes lettres, ainsi que le test d'effet de boîte et les prédictions P1 à P3. Seul un chronométrage de 320 balayages (N = 2 500, une graine, jeté) l'a précédé.

## Résultat en bref

1. **[M] À 1 280 balayages, le spectre dépend de τ ; aucun effet de β n'est détecté** (N = 2 500, 4 graines ; référence β = 0,30, τ = 0,50, 8 graines : L₁c/r_N = 2,974 ± 0,009). τ = 0,25 : 2,606 ± 0,016 ; τ = 1,00 : 3,95 ± 0,06. Ces deux valeurs touchent les bords de la fenêtre k ≤ 9 de l'estimateur (excès encore fort à k = 9 pour τ = 0,25, S(9) ≈ 7 contre 3,5 ; mode de boîte k = 1–2 très peuplé pour τ = 1,00) : elles dépendent de l'estimateur. β = 0,15 : 2,979 ± 0,027 ; β = 0,60 : 2,977 ± 0,028 (écarts appariés +0,006 ± 0,018 et +0,004 ± 0,027). **[M]** Ni l'état à τ = 0,25 ni celui à τ = 1,00 ne se trouvent sur la trajectoire de référence (vides, L₁c) entre 80 et 2 560 balayages : τ n'agit pas seulement comme une horloge.
   Prédictions déposées : P1 (« L₁c/r_N dans [2,6 ; 3,3] pour les quatre réglages, longueur fixée surtout par la géométrie en r_N ») est **réfutée** par τ = 1,00 ; à τ = 0,25 la valeur est sur la borne (2,606 ± 0,016 sur grille, 2,588 en S(k) exact) : non tranché pour ce réglage. P2 (« τ = 0,25 élève S_max, τ = 1,00 l'abaisse ») est **réfutée** : τ = 0,25 abaisse S_max (46,9 ± 1,3 contre 52,7 ± 1,8, −11 %, 2,7 σ) ; à τ = 1,00 la hausse (61,2 ± 5,0, +16 %, 1,6 σ, pic à la coquille 2) n'est pas significative. P3 (« β change S_max de moins de 30 % ») est vérifiée (−2 % et −1 %) ; prédiction peu exigeante (erreur ≈ 4 %).
2. **[M] À N = 2 500, jusqu'à 2 560 balayages, la longueur grossit, sans ralentissement détecté** (N = 2 500, 8 graines) : accroissements par doublement du temps, appariés par graine, Δ(640 → 1 280) = +0,125 ± 0,015 et Δ(1 280 → 2 560) = +0,113 ± 0,019 ; L₁c/r_N = 3,087 ± 0,020 à 2 560. Les accroissements par doublement ont crû de 160 à 1 280 balayages (−0,007 ; +0,050 ; +0,081 ; +0,125), puis restent stables (différence appariée du dernier au précédent : −0,01 ± 0,03) ; aucun ralentissement n'est détecté, à une résolution d'environ 20 % de Δ. Le critère déposé porte sur Δ(5 120 → 10 240) : **il n'est pas encore appliqué**.
3. **[M] Seconde taille (N = 5 000, 4 graines)** : L₁c/r_N = 2,746 ± 0,018 à 80 balayages, 2,947 ± 0,022 à 1 280, 3,032 ± 0,028 à 2 560 ; écart avec N = 2 500 à 2 560 balayages : +1,6 erreur combinée, sous le seuil déposé de 3 : aucun effet de boîte détecté. Mais le dernier accroissement y est plus faible : Δ(640 → 1 280) = +0,126 ± 0,013, Δ(1 280 → 2 560) = +0,085 ± 0,010, différence appariée −0,041 ± 0,008. À N = 2 500, la même différence (−0,013 ± 0,027) est compatible à la fois avec zéro et avec la valeur de N = 5 000. **[H]** Premier indice de ralentissement, sur 4 graines et un seul doublement ; il ne remplace pas le critère déposé.

**Verdict.** Le facteur entre la longueur de la condensation viable et r_N n'est pas universel : à durée égale, le spectre change nettement avec τ (L₁c/r_N de 2,6 à 4,0 entre τ = 0,25 et 1,00, valeurs dépendantes de l'estimateur aux deux bouts), alors qu'aucun effet de β, dans [0,15 ; 0,60], n'est détecté avec 4 graines. La question de l'arrêt reste ouverte : jusqu'à 2 560 balayages la longueur grossit encore aux deux tailles ; un ralentissement apparaît à N = 5 000 sur le dernier doublement, pas de façon détectable à N = 2 500. Aucun changement de statut ; armature V347.1 non touchée.

## Méthode

**Règle.** Celle de DEFI-R7 (`r7_periodique.py`), dont `r8_long.py` importe tels quels la géométrie périodique, les listes de cellules et les mesures : κ = 6,6, σ = 0,3·r_N, N//4 tentatives par balayage, un sommet isolé ne bouge pas, Metropolis sur la seule S locale du sommet déplacé, S(v) = ln(1 + triangles en v) − β·(écart-type / moyenne des degrés des voisins). Seule différence : β et τ passés en argument (ils étaient des constantes compilées). Bras « viab » seul. Départ `default_rng(1000 + g)` comme DEFI-R7 ; graine de chaque segment de dynamique = 7 919·g + instant d'arrivée, ce qui rend une trajectoire identique, à liste d'instants égale, qu'on la calcule d'un trait ou en reprenant les positions sauvegardées (vérifié : les instants 0 à 1 280 des graines 0 et 4, calculés deux fois, donnent les mêmes valeurs).

**Mesure.** L₁c = 1/k₁c, k₁c premier moment de l'excès (S − 1)₊ sur k ≤ ⌊0,8/r_N⌋ (9 à N = 2 500, 11 à N = 5 000), S(k) par FFT sur grille 64³ (DEFI-R7). Barres : erreur-type sur les graines ; accroissements appariés par graine.

**Séries** (déposées) : A, N = 2 500, 8 graines, jusqu'à 10 240 balayages prévus, 2 560 atteints ; B, N = 5 000, 4 graines, jusqu'à 2 560 ; C, N = 2 500, 4 graines, 1 280 balayages, (β, τ) ∈ {(0,15 ; 0,50), (0,60 ; 0,50), (0,30 ; 0,25), (0,30 ; 1,00)}. Les graines 0 à 3 de C ont les mêmes départs que les graines 0 à 3 de A (comparaison appariée possible, non utilisée dans les barres).

**Seconde implémentation** (`r8_second_mesure.py`, sans code commun avec la mesure de A) : facteur de structure exact |Σ_j exp(2iπ n·x_j)|²/N sur tous les vecteurs entiers des coquilles (aucune grille), recalculé sur les positions sauvegardées. Séries A, B et C, 28 graines au dernier instant : écart sur L₁c/r_N au plus 0,93 % (moyenne −0,59 %), fraction de vides identique : `ACCORD`. Elle contrôle la mesure (même estimateur, même coupure k ≤ 9, même grille 20³ pour les vides : elle ne peut pas voir l'effet de fenêtre), pas la dynamique ; la dynamique à β = 0,30, τ = 0,50 recoupe celle de DEFI-R7 (autres flux aléatoires) : 2,724 ± 0,019 contre 2,75 ± 0,02 à 80 balayages, 2,974 ± 0,009 contre 2,95 ± 0,01 à 1 280 (écarts de −1,0 et +1,8 erreur combinée).

## Mesures

Série A (N = 2 500, β = 0,30, τ = 0,50, 8 graines) :

| balayages | vides | L₁c/r_N | S_max | coquille du pic |
|---|---|---|---|---|
| 80 | 0,8102 ± 0,0008 | 2,724 ± 0,019 | 12,3 ± 0,3 | 4 (7 graines), 5 |
| 160 | 0,8464 ± 0,0011 | 2,717 ± 0,010 | 22,3 ± 0,7 | 4 |
| 320 | 0,8657 ± 0,0009 | 2,767 ± 0,010 | 29,9 ± 0,7 | 4 (7), 3 |
| 640 | 0,8785 ± 0,0009 | 2,849 ± 0,012 | 37,9 ± 1,3 | 3 ou 4 |
| 1 280 | 0,8922 ± 0,0008 | 2,974 ± 0,009 | 52,7 ± 1,8 | 3 |
| 2 560 | 0,9053 ± 0,0006 | 3,087 ± 0,020 | 69,6 ± 2,6 | 3 (7), 4 |

Série C (N = 2 500, 4 graines, 1 280 balayages) :

| β | τ | acceptation | vides | L₁c/r_N | S_max | S(1) | S(9) | coquille du pic |
|---|---|---|---|---|---|---|---|---|
| 0,30 (A, 8 graines) | 0,50 | 0,539 (sur 0–2 560) | 0,8922 ± 0,0008 | 2,974 ± 0,009 | 52,7 ± 1,8 | 9,6 | 3,4 | 3 |
| 0,15 | 0,50 | 0,542 | 0,8943 ± 0,0013 | 2,979 ± 0,027 | 51,6 ± 1,5 | 9,4 | 3,4 | 3, 3, 4, 3 |
| 0,60 | 0,50 | 0,541 | 0,8918 ± 0,0011 | 2,977 ± 0,028 | 52,1 ± 1,9 | 12,9 | 3,5 | 3 |
| 0,30 | 0,25 | 0,459 | 0,9107 ± 0,0007 | 2,606 ± 0,016 | 46,9 ± 1,3 | 6,2 | 7,1 | 3, 3, 4, 4 |
| 0,30 | 1,00 | 0,694 | 0,8471 ± 0,0034 | 3,95 ± 0,06 | 61,2 ± 5,0 | 14,3 | 1,1 | 3, 2, 2, 2 |

S(1) et S(9) : moyennes sur les graines, à 1 280 balayages.

Série B (N = 5 000, β = 0,30, τ = 0,50, 4 graines) :

| balayages | vides | L₁c/r_N | S_max | coquille du pic |
|---|---|---|---|---|
| 80 | 0,7036 ± 0,0026 | 2,746 ± 0,018 | 13,2 ± 0,2 | 5 |
| 160 | 0,7661 ± 0,0026 | 2,757 ± 0,024 | 24,0 ± 0,3 | 5 |
| 320 | 0,8004 ± 0,0027 | 2,770 ± 0,021 | 33,5 ± 1,9 | 4, 5, 5, 5 |
| 640 | 0,8217 ± 0,0019 | 2,821 ± 0,014 | 40,4 ± 1,8 | 4, 5, 5, 5 |
| 1 280 | 0,8390 ± 0,0014 | 2,947 ± 0,022 | 50,3 ± 1,7 | 4 |
| 2 560 | 0,8588 ± 0,0009 | 3,032 ± 0,028 | 71,2 ± 2,3 | 4 |

Seconde implémentation de la mesure sur les 28 graines (A et B à 2 560, C à 1 280) : écart moyen −0,59 %, au plus 0,93 % : `ACCORD` (`r8_second_mesure_sortie.txt`).

## Ce qui ne tient pas, ou pas encore

- **Arrêt.** Le critère déposé (Δ de 5 120 à 10 240 balayages) n'est pas appliqué : la série A s'arrête à 2 560. Rien n'est conclu sur l'arrêt ; on constate seulement l'absence de ralentissement jusqu'à 2 560. [OPEN]
- **τ = 1,00 et la boîte.** À τ = 1,00, le pic tombe sur la coquille 2 dans 3 graines sur 4, soit une longueur d'environ 5,8·r_N dans une boîte de 11,7·r_N : la boîte ne contient plus que deux longueurs. Avec S(1) ≈ 14, la valeur 3,95 n'est pas une longueur libre de la boîte ; elle n'a été mesurée qu'à N = 2 500. [OPEN]
- **τ agit aussi comme une horloge** (acceptation 0,459 à τ = 0,25, 0,694 à τ = 1,00). Mais aucun instant de la série A ne reproduit les deux états : τ = 0,25 a plus de vides (0,9107) que A à 2 560 balayages (0,9053) et un L₁c plus court (2,606) que tout instant de A (minimum 2,717) ; τ = 1,00 a les vides de A vers 160 balayages (0,847) et un L₁c (3,95) supérieur à toute valeur de A. [M] pour ce constat ; sous réserve des effets de boîte et de fenêtre ci-dessus.
- **Fenêtre de l'estimateur.** L₁c ne voit que k = 1 à 9 ; aux deux réglages extrêmes de τ le spectre déborde (S(9) ≈ 7 à τ = 0,25 ; S(1) ≈ 14 à τ = 1,00). Les valeurs de L₁c/r_N y dépendent de la coupure ; seule la direction (spectre décalé vers les grands k à τ bas, vers les petits k à τ haut) est robuste.
- **β.** « Aucun effet détecté » vaut à 4 graines (|ΔL₁c/r_N| < 0,06 à 2 σ, erreur ≈ 2 sur S_max), à 1 280 balayages et dans [0,15 ; 0,60].
- **Graines.** La graine de segment 7 919·g + 1 280 est commune aux séries A et C (mêmes flux aléatoires sur des états différents ; effet probablement négligeable, déclaré).
- σ/r_N non varié (le défi le demande aussi).

## Écarts au livrable

Le livrable de DEFI-R8 demande au-delà de 10 000 balayages, deux tailles, 8 graines, critère déposé, et au moins deux valeurs de β et de τ. Fait : critère déposé ; β et τ à deux valeurs chacun autour de la référence (4 graines, 1 280 balayages) ; série A à 8 graines jusqu'à 2 560 ; série B à 4 graines jusqu'à 2 560. Reste : prolonger A et B jusqu'à 10 240 (8 graines pour B) et appliquer le critère tel que déposé.

## Reprise (exécution suivante)

Les positions du dernier instant atteint sont dans `positions/` (un fichier `.npz` par graine et par réglage) ; `r8_long.py` reprend là où il s'est arrêté, sans rien recalculer, et la trajectoire est la même que si elle avait été calculée d'un trait.

```
pip install numba numpy scipy
cd contributions/R8_pilote-ia
I=0,80,160,320,640,1280,2560,5120,10240
python3 r8_long.py --N 2500 --graines 0:4 --instants $I --sortie r8_A_N2500_a.json   # ≈ 5 min par graine jusqu'à 5 120 sur un cœur, davantage ensuite
python3 r8_long.py --N 2500 --graines 4:8 --instants $I --sortie r8_A_N2500_b.json
python3 r8_long.py --N 5000 --graines 0:2 --instants $I --sortie r8_B_N5000_a.json
python3 r8_long.py --N 5000 --graines 2:4 --instants $I --sortie r8_B_N5000_b.json
python3 r8_analyse.py            # applique le critère dès que 10 240 est atteint
python3 r8_second_mesure.py r8_A_N2500_a.json r8_A_N2500_b.json
```
Coût mesuré sur 2 cœurs : 1 280 → 2 560 balayages ≈ 2 min par graine à N = 2 500, ≈ 4 min à N = 5 000 ; la dynamique ralentit à mesure que les amas se densifient.

## Reproduire cette note

```
python3 r8_long.py --N 2500 --graines 0:4 --instants 0,80,160,320,640,1280,2560 --sortie r8_A_N2500_a.json
python3 r8_long.py --N 2500 --graines 4:8 --instants 0,80,160,320,640,1280,2560 --sortie r8_A_N2500_b.json
python3 r8_long.py --N 2500 --graines 0:4 --instants 0,1280 --beta 0.15 --sortie r8_C_b015.json
python3 r8_long.py --N 2500 --graines 0:4 --instants 0,1280 --beta 0.60 --sortie r8_C_b060.json
python3 r8_long.py --N 2500 --graines 0:4 --instants 0,1280 --tau 0.25 --sortie r8_C_t025.json
python3 r8_long.py --N 2500 --graines 0:4 --instants 0,1280 --tau 1.0 --sortie r8_C_t100.json
python3 r8_long.py --N 5000 --graines 0:2 --instants 0,80,160,320,640,1280,2560 --sortie r8_B_N5000_a.json
python3 r8_long.py --N 5000 --graines 2:4 --instants 0,80,160,320,640,1280,2560 --sortie r8_B_N5000_b.json
python3 r8_analyse.py > r8_analyse_sortie.txt
python3 r8_second_mesure.py r8_A_N2500_a.json r8_A_N2500_b.json r8_B_N5000_a.json r8_B_N5000_b.json r8_C_*.json > r8_second_mesure_sortie.txt
```
Environ 25 min sur 2 cœurs au total. numba 0.68.1.

## Ce que ceci change

- Pour DEFI-R7 : « toute longueur propre à la règle est un multiple de r_N » reste vrai par construction, mais le facteur n'est pas universel : à durée finie, il dépend de τ (valeurs dépendantes de l'estimateur aux deux bouts). β, le seul terme de la S locale qui ne compte pas les triangles, n'a pas d'effet détecté sur la condensation dans cette plage.
- Rien au statut du programme ni à l'armature V347.1. Les portes physiques restent à 0/7. DEFI-R8 reste ouvert.

## Point le plus fragile

Le résultat sur τ repose sur deux valeurs, 4 graines, une seule taille et une seule durée ; la valeur à τ = 1,00 est proche de l'échelle de la boîte.

## Relecture hostile

Sous-agent IA (≈ 2 min 30), briefé avec la note, les scripts, les JSON et le texte du critère ; il a recalculé chaque nombre depuis les JSON avec son propre code (tous exacts) et passé la seconde mesure sur la série C. Bloquants retenus et corrigés : P1 à τ = 0,25 sur la borne (2,588 en S(k) exact) : non tranché pour ce réglage ; P2 « réfutée dans les deux sens » sur-affirmé (τ = 1,00 : +1,6 σ, non significatif) ; « τ fixe la longueur » retiré, effet de fenêtre de l'estimateur (S(9) à τ = 0,25, S(1) à τ = 1,00) ajouté au tableau et au texte ; « la croissance s'accélère en temps logarithmique » faux pour le dernier doublement, remplacé ; argument « horloge » remplacé par la comparaison mesurée avec la trajectoire de référence. Un bloquant écarté : « le critère déposé ne contient pas de seuils » venait d'un résumé du critère donné au relecteur ; le commentaire déposé contient les seuils en toutes lettres. Mineurs retenus : « aucun effet détecté » pour β avec la borne à 2 σ ; seconde implémentation non indépendante pour la fenêtre et les vides ; graine de segment commune aux séries A et C ; reproductibilité « à liste d'instants égale » ; compteurs d'acceptation et métadonnées de reprise (corrigés dans `r8_long.py` après les mesures : enregistrement des compteurs à chaque instant et vérification de N, β, τ à la reprise ; trajectoires inchangées) ; P3 peu exigeante. Non relu par une personne.
