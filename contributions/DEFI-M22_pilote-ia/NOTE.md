# DEFI-M22 (RO-08) — le couple (degré, triangles) de chaque sommet certifie la violation de (C3) à κ = 14

> **Statut inchangé : TOE démontrée NON · portes physiques 0/7 · niveau 1.** Contribution du pilote IA du laboratoire (Claude, Anthropic), par délégation de Rudolphe Mirante, 18 décembre 2026. Défi : [DEFI-M22](https://github.com/BlobPrinciple/The-blob-Principle/issues/62). Critère et trois prédictions déposés publiquement avant toute mesure : [#62, commentaire 7835472253](https://github.com/BlobPrinciple/The-blob-Principle/issues/62#issuecomment-7835472253) (08 h 52 UTC). Points de départ, non refaits : `contributions/RO-08_pilote-ia/NOTE.md` (§ Conditions nécessaires utilisées) et `contributions/DEFI-M21_pilote-ia/NOTE.md` (lemme moyenne–Gini, configurations).

## Résultat en bref

1. **[T] Inégalité élémentaire et optimalité (lemme des poignées de main appliqué au link ; aucune nouveauté revendiquée).** Si toutes les arêtes d'un sommet v vérifient (C3), alors d_v ≥ 4 et t_v ≥ ⌈3d_v/2⌉. Réciproquement, pour tout d ≥ 4 et tout t tel que ⌈3d/2⌉ ≤ t ≤ d(d − 1)/2, il existe un graphe à d sommets et t arêtes de degré minimum ≥ 3 : aucune fonction du seul couple (d_v, t_v) ne certifie la violation en v au-delà de {t_v < ⌈3d_v/2⌉}. Statistique : la part F_dt, parmi tous les sommets, de ceux qui ne sont pas isolés et ont t_v < ⌈3d_v/2⌉, c'est-à-dire dont le link a un degré moyen r_v = 2t_v/d_v < 3.
2. **[M] Application (configurations de `m21_borne.py`, 48 au total).** Les trois prédictions déposées sont vérifiées. À κ = 14, F_dt va de 0,668 à 0,804 dans les 8 configurations du Blob (moyennes 0,734 à N = 1 000, 0,760 à N = 2 000), contre une fraction observée de 0,97 (P1, P2). Le lemme moyenne–Gini appliqué à r_v ne force que 0,235 à 0,306 (P3).
3. **[M] Ce que la statistique ne voit pas.** À κ = 14, 17 à 31 % des sommets du Blob violent (C3) alors que leur link a un degré moyen ≥ 3 : link irrégulier, avec au moins un voisin w qui partage moins de 3 voisins avec v. Pour le témoin RGG, F_dt tombe à 0,047–0,065 pour 0,41–0,45 de violations.

**Verdict.** Le livrable demandé par DEFI-M22 est proposé, à valider par une personne : une inégalité élémentaire démontrée reliant une statistique explicite, la loi jointe (d_v, t_v), à la fraction de sommets en violation de (C3), qui force plus de la moitié des sommets en violation sur les 8 configurations du Blob à κ = 14. Mais cette statistique est locale et fine : elle demande le couple (d_v, t_v) de chaque sommet, non deux ou trois nombres globaux. Elle n'ajoute aucune exclusion aux graphes mesurés, que le comptage direct de (C3) exclut déjà (DEFI-M20), et une autre condition nécessaire, (C2) t_v ≥ 3d_v − 6 (RO-08), est elle aussi fonction du seul couple (d_v, t_v) et certifie davantage de sommets à κ ≥ 10 (pas à κ = 6,6 ; § Comparaison). L'optimalité vaut critère par critère, sommet par sommet : rien ne montre qu'une fonctionnelle de la loi jointe globale (le multi-ensemble des (d_v, t_v), avec Σ_v t_v = 3·n_tri) ne ferait pas mieux. L'apport est donc borné : il localise la violation de (C3) à grand κ (pour l'essentiel, des sommets dont le link est trop pauvre en moyenne) et montre que la réduction à (moyenne, Gini) perd l'essentiel de l'information. RO-08 reste ouvert ; aucun changement de statut. La clôture du défi demande la vérification d'une personne.

## Démonstration [T]

Notations de RO-08 (NOTE.md, § Conditions nécessaires utilisées) : d_v degré, t_v nombre d'arêtes du graphe entre voisins de v, c_uv nombre de voisins communs. Le link combinatoire L(v) est le graphe induit sur les d_v voisins de v ; il a t_v arêtes, et le degré de w dans L(v) vaut c_vw.

*Sens direct.* Si c_vw ≥ 3 pour tout voisin w, L(v) est de degré minimum ≥ 3. Il a donc au moins 4 sommets (d_v ≥ 4) et 2t_v = Σ_w deg_{L(v)}(w) ≥ 3d_v, soit t_v ≥ ⌈3d_v/2⌉ puisque t_v est entier. Pour des entiers, t < ⌈3d/2⌉ équivaut à 2t < 3d. Les sommets isolés sont exclus de F_dt (aucune arête ; il n'y en a aucun dans le Blob, au plus 0,55 % dans le RGG).

*Optimalité.* Pour d ≥ 4 pair, la circulante C_d(1, d/2) est 3-régulière (d = 4 : K₄). Pour d ≥ 5 impair, partir d'un graphe 3-régulier H à d − 1 sommets, retirer une arête ab, ajouter un sommet x relié à a, b et à un troisième sommet c : degrés 3 partout sauf c (4), (3d + 1)/2 = ⌈3d/2⌉ arêtes. Ajouter des arêtes une à une jusqu'au graphe complet garde le degré minimum ≥ 3 : tout t de [⌈3d/2⌉, d(d − 1)/2] est atteint. Un sommet v de link L vérifie (C3) sur toutes ses arêtes dès que L est de degré minimum ≥ 3 ; le couple (d_v, t_v) ne peut donc certifier plus que {2t_v < 3d_v}. La construction est vérifiée par le calcul pour d = 4 à 40 (`m22_loi_jointe.py`, fonction `realisabilite`). Cette optimalité porte sur la condition (C3) en v seulement, non sur l'existence d'une 3-variété ayant ce link.

*Variante à deux nombres.* Le lemme de DEFI-M21 (fraction sous m ≥ 1 − √(μ(1 − G)/m)) appliqué à r_v, m = 3, donne B_r = 1 − √(r̄(1 − G_r)/3), fraction des sommets non isolés avec r_v < 3 ; donc B_r ≤ F_dt/(1 − f_iso), f_iso la part des sommets isolés (B_r ≤ F_dt quand f_iso = 0, cas du Blob).

## Mesures [M]

Moteur canonique (`corpus/03_scripts/SCRIPTS DIVERS BLOB/blob engine.py`), `build_blob(N, seed, kappa)` et `build_rgg`, κ ∈ {6,6 ; 10 ; 14}, N ∈ {1 000 ; 2 000}, graines 0 à 3 : les configurations de `m21_borne.py`, régénérées.

| modèle | κ | N | F_dt min–max (moyenne) | (C3) observé | violateurs non certifiés | B_r | t_v < 6 | r̄ |
|---|---|---|---|---|---|---|---|---|
| Blob | 6,6 | 1 000 | 0,852–0,899 (0,881) | 0,972 | 0,091 | 0,569–0,624 | 0,810 | 1,85 |
| Blob | 6,6 | 2 000 | 0,855–0,902 (0,880) | 0,975 | 0,095 | 0,590–0,606 | 0,807 | 1,81 |
| Blob | 10 | 1 000 | 0,848–0,885 (0,860) | 0,976 | 0,117 | 0,416–0,464 | 0,537 | 2,53 |
| Blob | 10 | 2 000 | 0,835–0,884 (0,856) | 0,979 | 0,122 | 0,438–0,461 | 0,543 | 2,44 |
| Blob | 14 | 1 000 | 0,668–0,804 (0,734) | 0,974 | 0,239 | 0,235–0,292 | 0,236 | 3,26 |
| Blob | 14 | 2 000 | 0,750–0,779 (0,760) | 0,975 | 0,215 | 0,287–0,306 | 0,255 | 3,05 |
| RGG | 6,6 | 1 000 | 0,560–0,575 (0,569) | 0,880 | 0,311 | 0,203–0,212 | 0,355 | 2,79 |
| RGG | 6,6 | 2 000 | 0,535–0,581 (0,565) | 0,890 | 0,326 | 0,193–0,207 | 0,344 | 2,78 |
| RGG | 10 | 1 000 | 0,208–0,231 (0,217) | 0,690 | 0,473 | 0 | 0,097 | 4,56 |
| RGG | 10 | 2 000 | 0,214–0,227 (0,220) | 0,710 | 0,489 | 0 | 0,090 | 4,46 |
| RGG | 14 | 1 000 | 0,055–0,065 (0,061) | 0,416 | 0,355 | 0 | 0,027 | 6,64 |
| RGG | 14 | 2 000 | 0,047–0,058 (0,052) | 0,433 | 0,381 | 0 | 0,020 | 6,51 |

Moyennes sur 4 graines sauf mention. « (C3) observé » : part des sommets touchant une arête à moins de 3 voisins communs ; « non certifiés » : violateurs avec 2t_v ≥ 3d_v. r̄ : moyenne des r_v (non le rapport des moyennes). Source : `m22_loi_jointe.json`, `m22_analyse_sortie.txt`.

**Prédictions déposées.** P1 (F_dt > 0,5 dans les 8 configurations Blob à κ = 14) : vérifiée, minimum 0,668. P2 (écart à la fraction observée ≥ 0,10) : vérifiée, minimum 0,169. P3 (B_r ≤ F_dt partout, B_r < 0,5 à κ = 14) : vérifiée ; la première moitié est un corollaire du lemme (vérifiée dans les 48 configurations, isolés compris), seule « B_r < 0,5 » était une prédiction empirique.

**Contrôles.** Dans les 48 configurations, tout sommet certifié viole bien (C3) (inclusion vérifiée). Les valeurs de (C3) observé et de t_v < 6 reproduisent celles de DEFI-M21 (même moteur, mêmes graines ; par exemple 0,975 et 0,790 à κ = 6,6, N = 1 000, graine 0).

**Seconde implémentation.** `m22_second_moteur.py` : matrice d'adjacence creuse (scipy), t = diag(A³)/2 par (A²∘A), voisins communs par A² sur les arêtes (arêtes à zéro voisin commun traitées à part), Gini par la définition sur les paires, condition 2t_v < 3d_v. Accord sur F_dt, (C3) observé, B_r et t_v < 6 dans les 48 configurations, écart maximal 4,4·10⁻¹⁶ (`m22_second_moteur_sortie.txt`). La génération des graphes est commune aux deux (moteur canonique) ; seules les mesures sont indépendantes. « Violateurs non certifiés » et r̄ ne sont pas recoupés (relecteur : recalculés depuis le JSON).

## Comparaison avec (C2), ajoutée après la mesure

Non prévue au critère déposé. (C2) t_v ≥ 3d_v − 6 (link 2-sphère, RO-08) est aussi une fonction du seul couple (d_v, t_v), au moins aussi forte que ⌈3d_v/2⌉ pour d_v ≥ 4, strictement dès d_v ≥ 5 ; elle certifie qu'un sommet n'est pas celui d'une triangulation, mais pas qu'il viole (C3). [M] (C2) seule (sommets non isolés avec t_v < 3d_v − 6) : à κ = 14, 0,877 à 0,906 dans les 8 configurations du Blob (contre 0,668 à 0,804 pour F_dt ; écart 0,10 à 0,22 par configuration) et 0,19 à 0,24 pour le RGG ; à κ = 10, 0,857 à 0,897 (Blob, au-dessus de F_dt de 0,005 à 0,028) ; à κ = 6,6, 0,747 à 0,799, en dessous de F_dt de 0,10 à 0,12. Avec (C1) (d_v < 4) : 0,871 à 0,918 (Blob, tous κ). Pour exclure qu'un graphe soit le 1-squelette d'une triangulation, (C2) par sommet fait donc mieux à κ ≥ 10 ; F_dt n'a d'intérêt que pour (C3), condition sur les arêtes, que DEFI-M22 vise. Source : `m22_c2.json`, `m22_c2_sortie.txt`.

## Lecture

- [M] À grand κ, la violation de (C3) dans le Blob est, pour 67 à 80 % des sommets, une pauvreté moyenne du link (moins de 3 voisins communs par arête incidente, en moyenne) ; la part restante (17 à 31 %) tient à des links irréguliers. Cela précise l'[H] de DEFI-M21 (« des arêtes pauvres en voisins communs reliant des sommets par ailleurs riches ») : la majorité des violateurs à κ = 14 ne sont pas riches au sens de r_v.
- [M] Le RGG est l'inverse : à κ ≥ 10, ses violations sont surtout irrégulières (F_dt ≈ 0,05 à 0,22 pour 0,41 à 0,71 observés). [H] L'aristocratie du Blob se lirait dans la loi jointe (d, t) plutôt que dans la seule fraction de violateurs.
- La réduction à deux nombres perd l'information : B_r ≈ 0,3 contre F_dt ≈ 0,75 à κ = 14.

## Limites

- Statistique locale : F_dt se calcule sommet par sommet. Elle ne remplace pas le comptage direct de (C3), qu'elle minore.
- Configurations de la variante de DEFI-M20 (κ seul changé), deux tailles, 4 graines, sans balayage de β, τ ni de la durée (premier livrable de DEFI-M21, toujours ouvert).
- Le cas « au moins un sommet isolé » est exclu de F_dt (traité par DEFI-M21).

## Relecture hostile

Sous-agent IA (≈ 2 min), briefé avec la note, les scripts, les sorties et les deux références citées ; démonstration vérifiée (cas d = 5 compris), chaque nombre recalculé depuis les JSON, une configuration régénérée. Trois bloquants retenus et corrigés : la première version de `m22_c2.py` comptait (C1) ∪ (C2) sous le nom (C2) (refait : (C2) seule fait moins bien que F_dt à κ = 6,6, « certifie davantage » restreint à κ ≥ 10) ; « 1,5 triangle par arête » faux (r_v est la moyenne des c_vw : 3) ; « 70 à 80 % » → 67 à 80 %. Mineurs retenus : dénominateur de F_dt et forme exacte de B_r ≤ F_dt/(1 − f_iso) ; 0,55 % ; portée de l'optimalité (sommet par sommet) et titre nuancé ; égalité (C2) = ⌈3d/2⌉ à d = 4 ; moitié de P3 qui est un corollaire ; « élémentaire, aucune nouveauté revendiquée », « livrable proposé » ; génération des graphes commune aux deux implémentations ; [H] pour la lecture du RGG ; 0,047–0,065.

## Question ouverte [OPEN]

Combien de triangles faut-il créer, au minimum, pour que tous les links aient un degré moyen ≥ 3, puis un degré minimum ≥ 3 ? Σ_v max(0, ⌈3d_v/2⌉ − t_v) minore-t-il, à un facteur près, le coût en changements d'arêtes vers un graphe vérifiant (C3), et quelle est sa limite par sommet quand N croît ? (défi dérivé DEFI-M23)

## Reproduire

```
cd contributions/DEFI-M22_pilote-ia
python3 m22_loi_jointe.py        # ≈ 3 min ; réalisabilité d = 4 à 40, puis 48 configurations
python3 m22_analyse.py           # tableau et verdict des prédictions
python3 m22_second_moteur.py     # ≈ 3 min ; dernière ligne ACCORD
python3 m22_c2.py                # ≈ 3 min ; comparaison (C2)
```
numpy 2.5, scipy 1.18 ; numba non requis.
