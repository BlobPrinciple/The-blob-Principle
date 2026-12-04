# DEFI-M21 (RO-08), voie « argument démontré » — une concentration des triangles assez forte interdit (C3)

> **Statut inchangé : TOE démontrée NON · portes physiques 0/7 · niveau 1.** Contribution du pilote IA du laboratoire (Claude, Anthropic), par délégation de Rudolphe Mirante, 4 décembre 2026. Défi : [DEFI-M21](https://github.com/BlobPrinciple/The-blob-Principle/issues/60), second livrable possible (« argument démontré reliant une mesure de concentration des triangles à la condition (C3) »). Points de départ, non refaits : `contributions/RO-08_pilote-ia/NOTE.md` (conditions (C1) à (C3), § Conditions nécessaires utilisées) et `contributions/DEFI-M20_pilote-ia/NOTE.md` (variante à κ seul changé).

**Critère et prédictions déposés publiquement avant la mesure** : [issue #60, commentaire du 4 décembre 2026](https://github.com/BlobPrinciple/The-blob-Principle/issues/60#issuecomment-7406468598).

## Résultat en bref

1. **[T] Lemme.** Pour des nombres x₁, …, xₙ ≥ 0 de moyenne μ > 0 et de Gini G = Σᵢⱼ |xᵢ − xⱼ| / (2n²μ), la fraction a des xᵢ inférieurs à un seuil m > 0 vérifie **a ≥ 1 − √(μ(1 − G)/m)**. La borne est atteinte (valeurs dans {0, m}). Le lemme est une conséquence élémentaire de l'identité classique G = 1 − E[min(X, Y)]/μ (différence moyenne de Gini ; voir S. Yitzhaki et E. Schechtman, *The Gini Methodology*, Springer, 2013) ; aucune nouveauté n'est revendiquée pour lui.
2. **[T] Conséquence pour (C3).** Si un graphe vérifie (C3) en chacune de ses arêtes, alors G_a ≤ 1 − 3/c̄ (Gini des voisins communs par arête, c̄ leur moyenne) et G_s ≤ 1 − 6/t̄ (Gini des triangles par sommet, t̄ leur moyenne, s'il n'a pas de sommet isolé). Au-delà, une fraction au moins B_a = 1 − √(c̄(1 − G_a)/3) des arêtes viole (C3), et une fraction au moins B_s = 1 − √(t̄(1 − G_s)/6) des sommets est isolée ou touche une arête qui viole (C3). Une concentration des triangles au-dessus de ces seuils est donc incompatible avec le 1-squelette d'une triangulation simpliciale d'une 3-variété fermée (cadre de RO-08). Les seuils sont optimaux pour la seule donnée (moyenne, Gini) : avec n − 1 valeurs égales à m et une valeur grande, G tend vers 1 − m/μ quand n croît, sans aucune valeur sous m [T].
3. **[M] Application (variante de DEFI-M20, κ ∈ {6,6 ; 10 ; 14}, N ∈ {1 000 ; 2 000}, 4 graines).** Les trois prédictions déposées sont vérifiées. Par sommets, la concentration force à elle seule au moins 37 % de sommets en violation à κ = 6,6 (minimum par configuration 0,372, moyenne 0,42 ; 8 configurations sur 8), mais plus rien à κ = 14 (B_s = 0 dans 8 sur 8). Par arêtes, elle force au moins 13,5 % d'arêtes en violation dans les 24 configurations du Blob (0,135 à 0,310 par configuration), et plus rien pour le témoin RGG à κ ≥ 10.

**Verdict.** La question de DEFI-M21 reçoit une réponse partielle, dans un seul sens. Une concentration des triangles sur les **arêtes** (Gini des voisins communs au-dessus de 1 − 3/c̄) est incompatible avec (C3), et les configurations du Blob mesurées sont toutes au-dessus de ce seuil, à tous les κ testés. À partir de la seule paire (t̄, G_s), l'aristocratie des **sommets** mesurée par DEFI-M20 ne force plus la violation à κ = 14 : là, seule la borne par arêtes reste non triviale. Le lemme n'ajoute aucune exclusion pour les graphes mesurés, que le comptage direct exclut déjà (DEFI-M20) ; son intérêt est d'être un critère tiré de deux statistiques seulement (moyenne et Gini). La borne ne minore qu'une partie de la violation mesurée (en moyennes : 0,14 à 0,30 forcés contre 0,47 à 0,65 observés). Elle ne dit rien d'un réglage (β, τ, durée) non mesuré : le premier livrable de DEFI-M21 (balayage) reste à faire. RO-08 reste ouvert ; aucun changement de statut.

## Démonstrations

**Lemme [T].** Soient X et Y deux tirages indépendants, uniformes avec remise, parmi les xᵢ. Alors G = E|X − Y| / (2μ), et |x − y| = x + y − 2 min(x, y), d'où E|X − Y| = 2μ − 2 E[min(X, Y)]. Comme les xᵢ sont ≥ 0, min(X, Y) ≥ m dès que X ≥ m et Y ≥ m, donc E[min(X, Y)] ≥ m·P(X ≥ m)·P(Y ≥ m) = m(1 − a)². Ainsi 2μG ≤ 2μ − 2m(1 − a)², soit (1 − a)² ≤ μ(1 − G)/m, et a ≥ 1 − √(μ(1 − G)/m). Égalité : xᵢ ∈ {0, m}, une fraction a nulle ; alors μ = m(1 − a), G = a, et la borne vaut a. ∎

La formule G de ce lemme est celle du moteur et de DEFI-M20 (`m20_kappa.py`, fonction `gini`, forme triée Σ(2i − n − 1)x₍ᵢ₎ / (n Σx), algébriquement égale à la double somme ; `m20_second_moteur.py`, l. 5).

**Conséquence [T].** (C3) : chaque arête uv a au moins 3 voisins communs (RO-08, NOTE.md, § Conditions nécessaires utilisées, l. 31 : le link de l'arête est un cercle triangulé). Côté arêtes : appliquer le lemme à c(e), m = 3 ; Σ_e c(e) = 3·n_tri, donc c̄ = 3·n_tri/|E|. Côté sommets : si v n'est pas isolé et si toutes ses arêtes vérifient (C3), une arête vw a 3 voisins communs, donc d_v ≥ 4 ; et 2t_v = Σ_{w∼v} c(vw) ≥ 3d_v ≥ 12, donc t_v ≥ 6. L'ensemble {t_v < 6} est donc inclus dans {v isolé} ∪ {v touche une arête violant (C3)} ; appliquer le lemme à t_v, m = 6, t̄ = 3·n_tri/N. ∎

Ces bornes sont des conditions nécessaires ; les respecter ne fait pas une triangulation.

## Mesures (moyennes sur 4 graines)

Moteur canonique `corpus/03_scripts/SCRIPTS DIVERS BLOB/blob engine.py` importé tel quel, `build_blob(N, seed, kappa=κ)`, β = 0,30, τ = 0,50, pool_fac = 1,6, therm_fac = 120 ; témoin `build_rgg` au même κ (même |E|, sans viabilité). Mêmes graines 0 à 3 que DEFI-M20. Seuil G : 1 − 6/t̄ (sommets) ou 1 − 3/c̄ (arêtes) ; « observé » : fraction mesurée.

| modèle | κ | N | G_s | seuil | B_s | t_v < 6 | sommets C3 | G_a | seuil | B_a | arêtes C3 observées |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blob | 6,6 | 1 000 | 0,871 | 0,626 | 0,417 | 0,810 | 0,972 | 0,680 | 0,382 | 0,280 | 0,640 |
| Blob | 6,6 | 2 000 | 0,865 | 0,603 | 0,418 | 0,807 | 0,975 | 0,677 | 0,345 | 0,297 | 0,645 |
| Blob | 10 | 1 000 | 0,819 | 0,779 | 0,097 | 0,537 | 0,976 | 0,665 | 0,446 | 0,220 | 0,597 |
| Blob | 10 | 2 000 | 0,814 | 0,765 | 0,111 | 0,543 | 0,979 | 0,661 | 0,413 | 0,241 | 0,599 |
| Blob | 14 | 1 000 | 0,732 | 0,848 | 0 | 0,236 | 0,974 | 0,609 | 0,469 | 0,141 | 0,472 |
| Blob | 14 | 2 000 | 0,737 | 0,838 | 0 | 0,255 | 0,975 | 0,615 | 0,433 | 0,176 | 0,503 |
| RGG | 6,6 | 1 000 | 0,478 | 0,465 | 0,012 | 0,355 | 0,880 | 0,346 | 0,117 | 0,139 | 0,381 |
| RGG | 6,6 | 2 000 | 0,460 | 0,451 | 0,008 | 0,344 | 0,890 | 0,338 | 0,095 | 0,144 | 0,387 |
| RGG | 10 | 1 000 | 0,407 | 0,771 | 0 | 0,097 | 0,690 | 0,297 | 0,428 | 0 | 0,153 |
| RGG | 10 | 2 000 | 0,389 | 0,763 | 0 | 0,090 | 0,710 | 0,291 | 0,406 | 0 | 0,163 |
| RGG | 14 | 1 000 | 0,362 | 0,884 | 0 | 0,027 | 0,416 | 0,265 | 0,595 | 0 | 0,051 |
| RGG | 14 | 2 000 | 0,342 | 0,880 | 0 | 0,020 | 0,433 | 0,258 | 0,581 | 0 | 0,053 |

Source : `m21_borne.json`, `m21_analyse_sortie.txt`. Les valeurs de G_s, de la fraction des sommets C3 et des arêtes C3 du Blob reproduisent celles de DEFI-M20 (même moteur, mêmes graines ; par exemple G_s = 0,871, sommets C3 = 0,972 et arêtes C3 = 0,640 à κ = 6,6, N = 1 000). Aucun sommet isolé dans le Blob ; le RGG en a au plus 0,5 %.

**Critère (déposé d'avance).** P1 : B_s ≥ 0,30 à κ = 6,6 dans les 8 configurations du Blob — **vérifiée** (minimum 0,372). P2 : B_s = 0 à κ = 14 dans au moins 6 sur 8 — **vérifiée** (8 sur 8). P3 : B_a ≥ 0,10 dans les 24 configurations du Blob et B_a(Blob) > B_a(RGG) dans au moins 22 sur 24 — **vérifiée** (24 sur 24 et 24 sur 24 ; minimum 0,135).

**Contrôles.** Dans les 48 configurations : borne ≤ fraction observée (sommets et arêtes) et inclusion {t_v < 6} ⊂ {isolé} ∪ {C3 violé} vérifiées.

## Lecture

- À κ = 6,6, la seule concentration des triangles par sommet impose qu'au moins 37 % des sommets soient en violation ; le RGG, moins concentré, n'est contraint qu'à environ 1 % (moyennes 0,008 et 0,012), et pour lui B_s minore « isolés + violations », non les violations seules.
- Quand κ croît, le seuil 1 − 6/t̄ monte (0,60–0,63 → 0,84–0,85) et le Gini du Blob descend (0,87 → 0,73–0,74) : ils se croisent entre κ = 10 et κ = 14. La paire (t̄, G_s) cesse alors de suffire à démontrer la violation ; or la fraction de sommets en violation reste à 97 % (DEFI-M20). [H] À grand κ, l'obstacle n'est plus « des sommets sans triangle » (t_v < 6 : 81 % → 24 %) mais des arêtes pauvres en voisins communs reliant des sommets par ailleurs riches.
- Le Gini des arêtes du Blob reste au-dessus de son seuil à tous les κ testés (écart moyen 0,14 à 0,33), et cet écart se resserre quand κ croît (0,30 et 0,33 à κ = 6,6 ; 0,14 et 0,18 à κ = 14) ; rien n'est extrapolé au-delà de κ = 14.

## Recoupement

`m21_second_moteur.py`, sans code commun pour les mesures : (1) lemme vérifié exhaustivement sur 72 009 cas (tous les multi-ensembles d'entiers 0 à 9 de taille 1 à 6, seuils 1 à 9, Gini par double somme directe) : aucun contre-exemple, égalité atteinte ; (2) mesures refaites par matrices creuses ((A²)ᵤᵥ sur les arêtes, t_v = (A²∘A) sommé / 2) et Gini par histogramme des valeurs entières, sur les 24 configurations à N = 1 000 (Blob et RGG) : 192 comparaisons, écart maximal 6,7·10⁻¹⁶, **ACCORD**. La génération des graphes n'est pas indépendante (même moteur, déterministe à graine fixée) : seules les mesures le sont.

## Limites

- Variante, non A_Gibbs canonique (κ seul changé, comme DEFI-M20) ; ni β, ni τ, ni la durée de la chaîne ne sont variés : le premier livrable de DEFI-M21 reste ouvert.
- Les bornes sont des inégalités élémentaires, grossières : elles ne minorent qu'une partie des violations observées (côté arêtes, par configuration, 0,135 à 0,310 forcés contre 0,44 à 0,67 observés).
- Les seuils dépendent de c̄ et t̄ : un réglage qui créerait beaucoup plus de triangles (c̄ ≫ 3) pourrait garder un Gini élevé sans être contraint par ce lemme.
- Deux tailles et 4 graines par point ; N = 4 000 non refait (DEFI-M20 l'a mesuré pour G_s).

## Question ouverte

[OPEN] Le Gini des voisins communs par arête du Blob reste-t-il au-dessus de 1 − 3/c̄ sous tous les réglages (κ, β, τ, durée) qui gardent l'aristocratie ? Si oui, l'indicateur (c̄, G_a) suffirait à détecter la violation pour ces réglages (mesure, non démonstration) ; sinon, le réglage qui passe sous le seuil est le candidat à mesurer en premier pour DEFI-M21. Une statistique au-delà de (moyenne, Gini) — par exemple la loi jointe du degré et des triangles — peut-elle forcer une fraction de sommets en violation supérieure à 0,5 à κ = 14 (DEFI-M22) ?

## Reproduire

```
pip install numba   # le moteur l'utilise
python3 contributions/DEFI-M21_pilote-ia/m21_borne.py          # ≈ 1 min
python3 contributions/DEFI-M21_pilote-ia/m21_analyse.py
python3 contributions/DEFI-M21_pilote-ia/m21_second_moteur.py  # ≈ 1 min ; dernière ligne ACCORD
```

Fichiers : `m21_borne.py`, `m21_analyse.py`, `m21_second_moteur.py`, `m21_borne.json`, `m21_second_moteur.json` et les sorties `*_sortie.txt`.
