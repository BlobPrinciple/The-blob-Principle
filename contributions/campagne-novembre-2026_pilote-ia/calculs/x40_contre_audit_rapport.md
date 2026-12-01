# Contre-audit indépendant de X-40

Contre-auditeur : une IA de la même famille que le pilote. Code écrit à neuf, sans importer de programme du laboratoire. Version du carnet auditée : celle modifiée le 1er décembre à 7 h 16 (SHA-256 commençant par `942adc7c812017fe`). Le pilote l'a modifiée pendant l'audit.

## 1. Ce qui tombe ou doit être corrigé, par gravité

**A. Phrases qui disent plus que les calculs.**

1. **Section 416, point 1** : « Ce carnet monte une marche : il lit sur le tissu le cycle de la matière ». La section 424 dit le contraire (« Le tissu ne peut pas la monter »), et la section 419 aussi (« la moitié "retour" de son cycle n'a pas de place »). *Correction :* « Ce carnet lit sur le tissu la charge de l'auteur. La moitié "retour" de son cycle n'y a pas de place (T45). Il ne monte aucune marche. »
2. **Section 416, point 3** : « c'est sa phrase que le calcul retrouve ». La phrase de l'auteur oppose une loi de puissance, vue par l'observateur, à une exponentielle vécue par le substrat. Sous le mur, aucune exponentielle n'existe, et la section 421 le dit elle-même : le substrat n'y « continue » pas « en dessous ». *Correction :* « le calcul retrouve une loi de puissance, mais aucune exponentielle en dessous : la phrase de l'auteur n'est pas retrouvée, seulement sa première moitié. »
3. **Section 424** : « Le seul étage qui soit dans sa bande de construction est le plus jeune ». **Section 426** : « seul le dernier étage est en construction ». Deux défauts. (i) « Étage » désigne ici l'âge d'un lien en paliers, alors que le carnet a déclaré retenir l'étage du livre (ligne 9). (ii) La phrase est fausse sous la règle de T35. Les liens d'âge 1 y ont une charge moyenne de +1,371, et 5,7 % seulement sont ≤ 0 (`T35c_10x13.out`, qui concorde avec le carnet : 1,37). *Correction :* « Quand toutes les cellules enfantent, seuls les liens du dernier palier ont une charge positive ; sous la règle de T35, ceux des deux dernières générations. »
4. **Section 426** : « le paroxysme est franchi dès la première génération qui suit le premier tétraèdre ». Quand toutes les cellules enfantent, la charge 0 est *atteinte* au palier 1 et franchie seulement au palier 2 (`paliers_6.out`). *Correction :* « atteint au palier 1 et franchi au palier 2 quand toutes les cellules enfantent ; franchi à la génération 4 sous la règle de T35. »
5. **Section 426** : « Cela donne un pont : […] sa relation de Gauss y est un théorème (T45) ». La somme 12 vaut sur toute triangulation fermée d'une variété de dimension 3. L'entourage de chaque sommet est une 2-sphère, et la formule d'Euler donne Σ(6 − n) = 6V′ − 3F′ = 12. Elle ne témoigne donc d'aucun lien propre au moteur de l'auteur. *Correction :* « La charge de l'auteur se définit telle quelle sur la surface du tissu, qui évolue par deux des mouvements de son moteur (1 → 4 et 2 → 3). La somme 12 y vaut, comme sur toute triangulation fermée de dimension 3. »
6. **Section 424** : « le tissu n'a pas de troisième voie, parce qu'il lui manque la démolition ». Une seule position du mur a été essayée (la charge 0), avec deux ordres de naissance. Le « parce que » n'est pas démontré. *Correction :* « Sous les règles essayées (sans mur, ou mur à la charge 0), seuls ces deux régimes apparaissent. »
7. **Section 420** : « Dans les mots de l'auteur : […] dans son moteur, il est une pellicule ». Le mot « pellicule » n'est pas dans le master. La définition de « fermé » est bien la même (« ses cinq tétraèdres sont recouverts », tome V343). En revanche, la mesure de l'auteur est faite à taille fixe (« L = 4, 3·10⁶ pas »), alors que le tissu grandit sans borne : dans une croissance, la part des tuiles ouvertes est celle du front. *Correction :* « Avec le vocabulaire de l'auteur », plus cette réserve.

**B. Points fragiles ou imprécis.**

8. **Clause S8 (i), verdict « vraie ».** Elle est exacte pour les graines scellées (6 tirages gelés sur 20). Avec mes 20 graines, 8 tirages gèlent (4 à 9 constituants, 4 à 10), et 11 sur mes 26 tirages en tout. La clause serait fausse sur un autre tirage. À signaler comme fragile.
9. **Hypothèse cachée dans T45.** Le lemme E (i), les « six tuiles autour du triple » en E (ii), et « la plus proche des tuiles qui les contiennent tous deux » dans le lemme G supposent tous une même chose : les tuiles qui contiennent un, deux ou trois constituants donnés forment une seule classe w·W_J. Autrement dit, le stabilisateur d'un sommet est le sous-groupe parabolique. Fait classique (Humphreys, §5.13, cité de mémoire), mais ni (K1) ni (K2) tels qu'énoncés dans X-38 : à ajouter aux faits admis.
10. **Appui sur X-25 bis.** X-25 bis a établi la surface pour une seule règle. Pour un ensemble clos par ascendance quelconque, le fait utile (la surface est une 3-variété fermée, et rien ne s'y fait par trois cellules) découle du lemme G lui-même : on part du bord d'un simplexe, et seuls les mouvements 1 → 4 et 2 → 3 interviennent. Le dire rend T45 autonome.
11. **Nombre de constituants de la construction.** La section 420 dit « 13 constituants en tout », la section 416 (point 14) dit « 14 constituants ». Il y en a 13 avant z, 14 avec lui (`construit.out`).
12. **Barreaux.** Les bornes sont arrondies à l'entier le plus proche. Or « la génération où le rapport atteint » est un plafond. Avec des plafonds : femtomètre, règle de T35, 83 à 86 ; ångström, règle de T35, 104 à 107 ; zeptomètre, toutes les cellules, 52 à 55 (`barreaux.out`). Écart d'une unité, sans effet.

## 2. Tableau

| Point | Verdict | Preuve |
|---|---|---|
| A1, preuves (K5), D, E, F, G, T45 | confirmé, sous la réserve 9 | Lecture ligne à ligne ; le fait D est juste, la descente se fait de trois pas par tour. (K5) est correct et classique ; je n'ai pas eu le livre de Björner et Brenti en main. |
| A2, T45 sur la règle « toutes les cellules » | confirmé | `paliers_6.out` : 7 285 naissances, 0 exception à (b) ; somme 12, nombres de liens et de cellules, et F (compté à la main, triple par triple) exacts aux paliers 0 à 6 ; spectres, charges des liens de la racine (0, −3, −9, −12, −15, −21) et table par âge identiques au carnet |
| A2 bis, règle de T35 (mes tirages) | confirmé | `T35c_10x13.out` : 61 390 naissances, 0 exception ; génération 4 : 73,68 %, 13,16 % et 13,16 % ; génération 13 : moyenne 1,4554 à 1,4581, minimum −21 à −14 ; une seule tuile fermée |
| A3, ensembles tirés par mes règles | confirmé | `hasard_*.out` : 56 000 naissances, 0 exception, k ≤ 2, plus grande charge 3, au plus 6 voisins communs à un triple |
| A4, deux anneaux | confirmé ; borne lâche | `construit.out` : la charge passe de −4 à −3. `hasard_cousines_10x3000.out` et `hasard_ancetres_8x2500.out` : 2 805 doubles fermetures ; une charge ne monte jamais hors d'elles, toujours sur un seul lien, et vaut au plus −3 après la montée (le carnet démontre ≤ 2) ; jamais trois anneaux |
| B, S3 | confirmé | `S3_7.out` : deux descentes pour 0, 0, 0, 10, 30, 120, 390, 1 350 tuiles ; aucune à trois ; 1 900 sur 1 900 dans un anneau |
| C, T46 corrigé | confirmé ; l'étiquette [T] est méritée | `T46.out`, simulation littérale du mur, deux lectures de la règle des mères : 16 états figés à 10, 4 figés à 9 ; la naissance de la génération 5 ferme un anneau dans les 4 cas ; depuis R : 120 ordres sur 120, puis 0 |
| D, mur asynchrone | confirmé ; S8 (i) fragile | `bilanmur.out` : 12 survivants sur 20, de 580 à 601 constituants, 6,76 à 7,58 naissances par balayage, exposant 0,92 à 1,05, 98,63 à 98,83 % d'empêchés, 0 anneau, charges 0 à 3, 35,4 à 36,1 % à la charge 0, 0,70 à 0,74 chiffre par balayage ; mères d'âge 1 : 65 % |
| D, explications | ajout | Au dernier balayage, aucune des 14 053 places prêtes n'a de partenaire né : l'absence d'anneau tient à la forme des brins, non à un refus du mur. Deux brins aussi depuis R (8 survivants sur 10) : ils ne viennent pas des deux côtés de K. Avec un ordre fixe : 8,0 naissances par balayage, 4 par brin. Ce n'est pas une simple chaîne (parents = les quatre derniers du brin dans 4 % des cas) |
| E, le clic | confirmé | `paliers_6.out` : parts 0,1667 ; 0,1667 ; 0,2308 ; 0,2453 ; 0,2431 ; 0,2483 ; délai d'un palier pour les 2 616 tuiles fermées |
| F, barreaux et table 415.4 | confirmé, réserve 12 | `barreaux.out` ; 0,5944 = (4,0474 − 2,2641)/3 ; colonne « sous le mur » refaite (`barreaux_mur.out`) : 18 à 21, 22 à 25, 26 à 30, 33 à 37 balayages ; 245 à 270 constituants |
| G, citations | confirmé | `citations.out` : 47 passages sur 52 sont mot pour mot dans leur source ; les 5 autres sont les mots du pilote, qui ne les attribue pas à l'auteur ; chiffres du tome V343 présents (152 999 ; 290 732 ; 99,55 ; 99,89 ; 1 870 ; 6 831 ; 322 millions) ; seul « pellicule » est attribué à tort (réserve 7) |
| H, fidélité à la prédiction | confirmé | La colonne « Prédit » rend le texte scellé. Omissions sans effet : nombre de tuiles par distance (S3), moyenne 1,3500 (S4), critères secondaires de S8 (ii). Toutes les clauses fausses sont déclarées en 416 |
| I, surévaluations | corrigé | Points 1 à 7 ci-dessus. Le carnet reste clair : ni l'atome, ni le proton |
| J, T44 de X-39 | confirmé | Preuve relue. `T44_10x12.out` : 30 680 constituants sur 30 680 vérifient d = g − 3 avec un plus court chemin unique ; 0 place remplie à deux générations différentes |

## 3. Ce que je n'ai pas contrôlé

- Le moteur de l'auteur (tome V343) : cité, non rejoué.
- Björner et Brenti : je n'ai pas consulté l'ouvrage.
- Le chapitre de trois citations du livre (« ne passe plus librement », « liant des atomes », « correspondre une configuration »).
- Les graines exactes du pilote : j'ai tiré les miennes, et mes nombres diffèrent par construction.
- Les 14 survivants à 400 balayages : je n'en ai que 3 (2 908 à 2 929 constituants, 99,7 % d'empêchés).
- La distance au départ (0,40 à 0,44) et les degrés des constituants (25 à 36, médiane 8).
- Le premier lancement arrêté (point 12 bis du carnet).
- Les modifications du registre de validation (`VALIDATION_DE_LA_COSMOGONIE.md`).
- Les faits de X-25 bis eux-mêmes.

**À nettoyer.** Une exploration a créé `x40_contre_audit/__pycache__/`. Le fichier `.pyc` contenait un chemin absolu. Je l'ai vidé, sans le supprimer : la règle interdit toute suppression. Ce dossier doit être retiré avant tout commit.

## 4. Fichiers et commandes

Toutes les commandes se lancent depuis `calculs/`, avec la sortie dans `x40_contre_audit/<nom>.out`.

| Commande | Sortie |
|---|---|
| `python3 -I x40_contre_audit/ca40.py S3 7` | `S3_7.out` |
| `python3 -I x40_contre_audit/ca40.py paliers 6` | `paliers_6.out` |
| `python3 -I x40_contre_audit/ca40.py hasard ancetres 8 1 2500` | `hasard_ancetres_8x2500.out` |
| `python3 -I x40_contre_audit/ca40.py hasard cousines 10 1 3000` | `hasard_cousines_10x3000.out` |
| `python3 -I x40_contre_audit/ca40.py hasard avide 4 1 1500` | `hasard_avide_4x1500.out` |
| `python3 -I x40_contre_audit/ca40.py construit` | `construit.out` |
| `python3 -I -B x40_contre_audit/ca40.py T46` | `T46.out` |
| `python3 -I x40_contre_audit/ca40.py mur 20 1 80 six` | `mur_six_20x80.out` |
| `python3 -I x40_contre_audit/ca40.py mur 6 21 400 six` | `mur_six_6x400.out` |
| `python3 -I x40_contre_audit/ca40.py mur 10 1 80 R` | `mur_R_10x80.out` |
| `python3 -I x40_contre_audit/ca40.py mur 5 1 80 six jeunes` | `mur_six_jeunes_5x80.out` |
| `python3 -I x40_contre_audit/ca40.py mur 5 1 80 six anciens` | `mur_six_anciens_5x80.out` |
| `python3 -I x40_contre_audit/ca40.py bilanmur x40_contre_audit/mur_six_20x80.out x40_contre_audit/mur_six_6x400.out x40_contre_audit/mur_R_10x80.out x40_contre_audit/mur_six_jeunes_5x80.out x40_contre_audit/mur_six_anciens_5x80.out` | `bilanmur.out` |
| `python3 -I x40_contre_audit/ca40.py barreaux` | `barreaux.out` |
| `python3 -I x40_contre_audit/ca40.py barreaux_mur x40_contre_audit/mur_six_20x80.out` | `barreaux_mur.out` |
| `python3 -I x40_contre_audit/ca40.py T35c 10 13 1` | `T35c_10x13.out` |
| `python3 -I x40_contre_audit/ca40.py T44 10 12 1` | `T44_10x12.out` |
| `python3 -I x40_contre_audit/ca40_citations.py ../../../../lecture/txt` (chemin relatif, lecture seule) | `citations.out` |
