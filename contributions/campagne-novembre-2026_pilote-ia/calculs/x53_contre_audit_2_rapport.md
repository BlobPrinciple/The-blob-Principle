# X-53 — contre-audit, seconde passe : le carnet

Contre-auditeur, seconde instance. Objet : le carnet de la seconde passe de X-53 (§ 556 à 570 et Sources), relu ligne par ligne contre les sorties du pilote (`x53_s4_structure.out`, `x53_regge_trame.out`, `x53_regge_echelles.out`), contre mes propres sorties (`x53_contre_audit/`) et contre le corpus (master, carnets, VERROUILLAGE, grille, scellé). Aucune requête web : ce qui dépend de la littérature extérieure est signalé comme non vérifiable ici.

Programmes de cette passe, tous lancés en `python3 -I`, dans `calculs/x53_contre_audit/` :

- `ca_b.out` régénéré proprement : `python3 -I ca_b.py 18 > ca_b.out`. La première ligne de la sortie énonce l'argument (« battements 9 à 18 ; sphère × droite jusqu'au battement 15 »). Les lignes de chronométrage du shell ont disparu.
- `ca_b_suite.py` : épaisseur (volume sur cube de la plus grande longueur) aux battements 9 à 18, et cliques du graphe des fils aux battements 9 à 15.
- `ca_b_point.py` : courbure estimée sur le cube de la maille qui contient un point fixé, aux battements 9, 12, 15 et 18.
- `ca_b_huitiemes.py` : tous les cubes de côté 1/8 strictement intérieurs, selon la règle de sélection du pilote, aux battements 9 à 18.

## 1. Corrections, de la plus grave à la moins grave

**C1. § 558 — la double désintégration bêta sans neutrino n'est pas absente du master.**
Le master la nomme dans la section EL : « Seesaw de type I, double désintégration bêta sans neutrino autorisée ». Le reste de la phrase tient : je ne trouve dans le master ni Lam, ni « symétrie horizontale », ni Chiribella, ni Masanes.
- Phrase fautive : « Sont absents du master et du laboratoire : la symétrie horizontale de Lam, les reconstructions du quantique de Chiribella et de Masanes, la double désintégration bêta sans neutrino. »
- Phrase proposée : « Sont absentes du master et du laboratoire : la symétrie horizontale de Lam, les reconstructions du quantique de Chiribella et de Masanes. Le master nomme la double désintégration bêta sans neutrino (EL : « autorisée » par le seesaw de type I), mais n'en tire aucun nombre. »
- La dernière clause est à vérifier par le pilote : je n'ai pas trouvé de taux ni de masse effective dans le master.

**C2. § 563 (K6) et § 570 (6) — « Les déficits décroissent tous comme le carré de la maille » est faux pour les fils en diagonale. L'erreur vient de moi.**
Dans ma première passe, j'ai étendu aux fils en diagonale une loi que je n'avais mesurée que sur les fils de la grille ; le pilote l'a reprise. Ce que montrent les sorties : les déficits moyens des fils de la grille décroissent comme h² ; la moyenne des fils en diagonale passe de 1,42 × 10⁻⁶ à 8,76 × 10⁻⁸, puis 5,3 × 10⁻⁹ et 3 × 10⁻¹⁰ (sphère, battements 9, 12, 15, 18). Elle est divisée par environ 16 chaque fois que la maille est divisée par deux, donc décroît à peu près comme h⁴. Les signes y sont mêlés et les extrêmes suivent h². Le rapport 1970 → 125 302 dit la même chose : 125 302 / 1970 ≈ 64 = 2⁶ sur trois divisions de la maille par deux, donc un facteur h² d'écart supplémentaire entre les deux familles.
- Phrase fautive (§ 563) : « Les déficits décroissent tous comme le carré de la maille ; c'est leur répartition qui ne tend pas vers la courbure locale. »
- Phrase proposée : « Les déficits des fils de la grille décroissent comme le carré de la maille. Ceux des fils en diagonale sont mille à cent mille fois plus petits, de signes mêlés, et leur moyenne décroît plus vite, à peu près comme la puissance quatrième de la maille. C'est leur répartition qui ne tend pas vers la courbure locale. »
- § 570, point (6) : remplacer « les déficits décroissent tous » par « les déficits de la grille décroissent comme h², ceux des diagonales plus vite ».

**C3. § 558 — la borne de LHAASO au second ordre n'est ni étiquetée ni plausible telle quelle.**
« LHAASO repousse l'échelle d'une violation de Lorentz au second ordre au-delà d'un centième de la masse de Planck. » La phrase n'a aucune étiquette de niveau, et les Sources n'en donnent pas la référence. Le master cite LHAASO et le sursaut GRB 221009A pour la dispersion linéaire, pas au second ordre. De mémoire, sans web et donc sous réserve : les bornes publiées au second ordre sont de l'ordre de 10⁻⁷ à 10⁻⁸ fois la masse de Planck, pas 10⁻². Le centième ressemble à une confusion avec l'ordre linéaire, où la borne dépasse la masse de Planck.
- Phrase proposée : « LHAASO, sur le sursaut GRB 221009A, borne l'échelle d'une violation de Lorentz : au-delà de la masse de Planck pour une dispersion linéaire, bien en deçà pour une dispersion quadratique [R, valeurs à relire dans l'article] ». Et ajouter l'article aux Sources.

**C4. § 564 — « l'écart tombe sous 0,000232 » : la valeur est atteinte, et elle vient de la sphère × droite.**
Dans `x53_regge_trame.out`, 0,000232 est l'écart du bloc de 48 cellules en sphère × droite (rapport 0,999768), au battement 15. Sur la sphère et l'hyperbolique au battement 18, l'écart maximal des blocs de 48 cellules est 0,000204 (mes blocs : 4,3 × 10⁻⁵ alignés et décalés sur la sphère, 6,0 × 10⁻⁵ en hyperbolique, à rayon plus court).
- Phrase fautive : « Dès que la région contient 48 cellules, l'écart tombe sous 0,000232, partout où je l'ai mesuré, jusqu'à 0,727 du centre pour un rayon de 2. »
- Phrase proposée : « Dès que la région contient un bloc de deux cubes sur deux sur deux (48 cellules), l'écart ne dépasse pas 0,000232, partout où je l'ai mesuré : 0,000204 au plus sur la sphère et l'hyperbolique au battement 18, 0,000232 en sphère × droite au battement 15 ; jusqu'à 0,727 du centre pour un rayon de 2. »

**C5. § 565 — « sur un objet où il est bien posé » va au-delà de ce qui est montré.**
Qu'un problème inverse soit bien posé suppose existence, unicité et stabilité. Le carnet montre seulement qu'une courbure donnée se lit sur la trame à partir de longueurs données ; il ne dit rien de l'unicité des longueurs, ni de leur stabilité.
- Phrase proposée : « Le problème inverse du master demeure ; il peut désormais être formulé sur un objet précis. Qu'il y soit bien posé (une loi des longueurs, une seule, stable) n'est pas montré. »

**C6. § 565 — Regge sans matière : ajouter « sans constante cosmologique ».**
La phrase « en dimension 3, les équations de Regge sans matière ne demandent que des déficits nuls » est juste en dimension 3 : la variation de l'action de Regge, par l'identité de Schläfli, donne ε = 0 sur chaque fil. Elle n'est juste que sans constante cosmologique. Avec Λ ≠ 0, les équations relient les déficits aux variations des volumes, et ne les annulent plus.
- Phrase proposée : « Aucune dynamique : en dimension 3, sans matière ni constante cosmologique, les équations de Regge ne demandent que des déficits nuls [R]. »

**C7. § 561 — Grimus et JUNO : deux verbes plus forts que les sources.**
(a) « Grimus écrit que la solution est presque unique » rapporte un texte que le laboratoire n'a pas lu en entier : la § 568 (5) prévoit de le « Lire en entier ». La phrase doit porter [E] tant que la lecture n'est pas faite. Je n'ai pas pu vérifier sans web le mot « presque » ni ce sur quoi porte l'unicité.
(b) « JUNO le confirme ou l'exclut » : une mesure ne confirme pas un motif de mélange ; elle le laisse compatible ou l'exclut. X-52, que la phrase invoque, parle d'échéance, non de confirmation.
- Phrases proposées : « Grimus écrirait que la solution est presque unique [E : citation à vérifier à la lecture complète]. » ; « X-52 donne l'échéance : JUNO le laisse compatible ou l'exclut à mesure que sa précision approche 0,5 %. »

**C8. § 560 (A4) — « la ligne de l'électron, la seule que JUNO mesure avec précision » est inexact.**
La ligne de l'électron dépend de θ₁₂ et de θ₁₃. JUNO mesure θ₁₂ (et Δm²) ; θ₁₃ vient surtout de Daya Bay. Avec JUNO seul, la ligne n'est donc pas mesurée avec précision.
- Phrase proposée : « rien sur la ligne de l'électron, la mieux connue : θ₁₂ par JUNO, θ₁₃ par Daya Bay. »

**C9. § 566 (3) — Masanes, Galley et Müller sans niveau ni conditions dans la phrase « Sert ».**
Le tableau du § 558 étiquette ce résultat [R] et précise « en dimension finie ». La phrase de la § 566 le reprend sans étiquette et sans la condition.
- Phrase proposée : « (3) Pour le quantique : si le cadre unitaire est acquis, en dimension finie, la règle de Born n'est pas à dériver à part (Masanes, Galley, Müller [R], sous leurs postulats). »

**C10. § 564 — épaisseur : « à aucun battement » dit plus que ce qui a été mesuré.**
Les valeurs sont justes et je les retrouve à la cinquième décimale. Battement 18 : 0,02910 sur la sphère, 0,02641 en hyperbolique. En plat, minimum 0,02946. Mais elles portent sur les battements 9 à 18.
- Phrase proposée : « … ne descend pas sous 0,029 en plat, 0,027 sur la sphère, 0,024 en hyperbolique, aux battements 9 à 18 (en plat, la suite est périodique de période 3). »
- Remarque : les minima, battement 18 compris, valent 0,0295, 0,0271 et 0,0241. Les seuils 0,029, 0,027 et 0,024 sont donc des arrondis par défaut. Ils sont corrects.

**C11. § 563 — « K2 à 4 × 10⁻¹⁵ près » : la tolérance dépend du calcul.**
Le pilote obtient 3,55 × 10⁻¹⁵ ; mon calcul indépendant, jusqu'à 8,9 × 10⁻¹⁵. Les deux reviennent à zéro en double précision.
- Phrase proposée : « à 10⁻¹⁴ près (zéro en double précision) ».

## 2. Point de lecture, sans correction exigée

**§ 556 (3), « l'erreur ne diminue pas quand la maille diminue ».** En première passe, la phrase s'appuyait sur des maxima pris sur des régions qui changent d'un battement à l'autre. `ca_b_point.out` la teste à position fixée. Pour chacun de trois points, on prend le cube de la maille qui le contient, aux battements 12, 15 et 18. Sur la sphère, les rapports sont 0,9881 / 0,9844 / 0,9845 ; 1,0222 / 0,9966 / 1,0263 ; 1,0222 / 0,9929 / 0,9878. En hyperbolique, ils sont 1,0127 / 1,0162 / 1,0161 ; 0,9772 / 1,0036 / 0,9727 ; 0,9772 / 1,0074 / 1,0126. L'écart reste de 1 à 3 % et ne décroît pas : la phrase tient à position fixée. Le battement 9 (0,54 et 0,57) est un cube grossier et n'entre pas en compte.

**Limite 2 confirmée.** `ca_b_huitiemes.out` : avec la règle du pilote, les cubes de côté 1/8 strictement intérieurs sont exactement les quatre cubes de U. À chaque battement, leurs rapports sont identiques à la sixième décimale : 0,999957 sur la sphère, 1,000043 en hyperbolique, au battement 18. U équivaut bien à un seul cube.

Note de méthode : une première version de ce programme acceptait c1 − c2 ≥ 1 et c0 − c1 ≥ 1. Elle retenait ainsi 20 cubes, dont 16 touchent les faces obliques, et donnait des écarts jusqu'à 0,23. Ces cubes portent des fils de bord, sans déficit. Cette version est écartée et seule la version stricte est déposée. Le piège mérite d'être noté pour toute suite : une région qui touche le bord du tétraèdre perd de la courbure.

## 3. Ce qui est vérifié

**Nombres.**
- § 560 : le tableau somme à 99 ; 63/36 ; A3 « 0,07 ou plus » (0,0724) ; A4 « 0,15 à 0,26 » (0,148 à 0,262).
- § 563 : 262 144 cellules, 47 905 sommets, 318 240 fils ; tableau U ; « 3,97 à 4,03 » ; K6 4,0 × 10⁻⁵ et 8,1 × 10⁻⁵, 3 × 10⁻¹⁰ et 1 × 10⁻⁹, 4560 fils négatifs, 1970 et 125 302.
- § 564 : tableaux ; 6,3 × 10⁻¹⁰ ; 0,727 ; blocs ; sphère × droite ; épaisseur (valeurs).
- Limite 6 et § 569 : facteurs 37/74/176/470 sur la sphère (470 avec l'écart stable de 4,257 × 10⁻⁵) et 36/72/172/460 en hyperbolique, d'où « 36 à 470 ».
- Cliques, battements 9 à 15 : 4-cliques = cellules, triangles = faces, aucune 5-clique (`ca_b_suite.out`).

**Citations.** Toutes les citations entre guillemets ont été retrouvées mot pour mot dans le corpus, sauf les paroles de l'auteur, déclarées comme telles :
- master CXL.4 ; « La gravité reste le problème inverse de géométrogenèse » (CXL.1) ;
- X-51 ; ligne C-154c du VERROUILLAGE (« aucune règle de mitose testée… ») ;
- grille (« limite continue ; courbure ») ;
- scellé (« Je ne connais pas le taux de convergence ; ces seuils sont des paris ») ;
- « Compléter le tri » (X-52).

La date du « 3 juillet » n'a pas été contrôlée.

**Corpus.**
- C-135c, théorème A : les cellules sont exactement les groupes tout liés ; une naissance sur un fil les conserve ; aucun groupe de cinq. La paraphrase est fidèle.
- X-26 K14 : le miroir renverse l'orientation.
- C-154c : « Cette géométrie n'est pas lisse » ; trame de 216 porteurs, 1512 fils, 1296 cellules ; fils portés par 4, 6 ou 8 cellules. C'est le même tissu de Tucker–Whitney que la trame de Maubach. L'affirmation de la § 565, « le défaut vient des fils égaux, pas du tissu », est donc fondée : sur ce tissu, la réalisation plate à longueurs 1, √2, √3 est exacte.
- Master : Nielsen–Ninomiya, génération de masse symétrique, géométrie non commutative, LHAASO / GRB 221009A (au premier ordre), Jacobson sont présents.
- V3 : Tsirelson par unitarité en DP.3 et DP.4 (« la borne sort de l'unitarité ») ; Gleason proposé en C-80, non établi (audit : définition manquante). La ligne du tableau est juste.

**Niveaux de lecture.** Hors C3, C7 (a) et C9, les phrases qui dépassent un résumé portent leur étiquette.

## 4. Mémoire de passe

Aucune information nouvelle sur l'auteur ou le projet n'est à retenir de cette passe.
