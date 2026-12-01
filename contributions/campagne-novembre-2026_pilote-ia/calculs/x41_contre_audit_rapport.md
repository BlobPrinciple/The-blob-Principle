# Contre-audit indépendant du carnet X-41

**1er décembre 2026.** Contre-auditeur : une IA (Claude), sans accès aux échanges du pilote. Auteur du Blob Principle : Rudolphe Mirante ; sa cosmogonie n'est pas jugée ici.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce contre-audit ne change ce bloc.

Pièces de ce contre-audit : dossier `calculs/x41_contre_audit/` (moteur en C écrit à neuf, scripts de lancement, sorties brutes `tours.out` et `complements.out`, résumés, relecture des nombres, contrôle des citations). Temps de calcul total : environ 45 secondes sur deux cœurs.

---

## 0. Verdict en une ligne par point

| Point | Verdict |
|---|---|
| E0 | Juste. |
| E1 | Juste. |
| E2 (identité) | Juste. |
| E2 (conséquence « n_c est le sommet du flux ») | **Inexacte d'une demi-classe.** n_c est le zéro de la différence arrière c(n) − c(n − 1), à 0,51 au-dessus du sommet du flux, dans tous mes tours. |
| E3 | Juste ; la phrase « elle mesure la durée du tour, non le tissu » est trop forte. |
| Moteur | **Reproduit** par un moteur indépendant : loi stationnaire, table du clic, n_c et valences du carnet retrouvés aux fluctuations près. |
| Nombres (sections 434 à 439) | Aucune erreur de recopie trouvée sur l'échantillon. Quelques arrondis et un mélange de jeux de graines (liste en section 3). Les barres d'erreur sur n_c sont sous-estimées d'un facteur 3 environ. |
| Citations | 17 sur 18 exactes ; un titre est recopié avec une autre casse. Les nombres attribués au tome sont exacts. |
| Phrases trop fortes | Neuf phrases à corriger (section 5), dont deux de fond : le « saut » de la section 437 et « celui-ci » de la section 434. |

---

## 1. Les preuves (section 432)

**E0 — juste.** Une 3-variété fermée a une caractéristique d'Euler nulle ; N₂ = 2N₃ donne N₁ = N₀ + N₃ ; la somme des valences vaut 6N₃ ; d'où n̄ = 6 − 6N₀/N₁. Contrôlé sur mon moteur à chaque fin de tour (N₁ = N₀ + N₃ exactement). La conséquence (charge moyenne strictement positive, nulle seulement si N₁/N₀ → ∞) est juste.

**E1 — juste.** Le 3→2 est le seul mouvement qui ôte une arête, et il exige n_e = 3. La mesure « zéro sur 322 millions » est une tautologie du jeu de mouvements ; elle n'éprouve que la correction du programme.

**E2 — l'identité est juste.** Un mouvement change chaque valence d'au plus une unité (vérifié : dans un 2→3, les trois arêtes du triangle perdent un tétraèdre, les six arêtes latérales en gagnent un, l'arête neuve naît à 3 ; l'inverse pour 3→2). Naissances et morts se font à 3, donc sous la frontière pour n ≥ 3. Mon moteur l'observe : l'écart c(n) − d(n + 1) reste borné par le nombre d'arêtes (au plus 143 événements pour N₁ jusqu'à 6 515).

**E2 — la conséquence tirée est inexacte.** Sur un tour long, d(n) ≈ c(n − 1), donc le bilan de la classe n a le signe de c(n) − c(n − 1). Le zéro du bilan est donc le zéro de la **différence arrière** du flux des « +1 », non son sommet. Pour une suite lisse, c(n) − c(n − 1) ≈ c′(n − ½) : le zéro tombe une demi-classe **au-dessus** du sommet. Mesuré sur mes 108 tours (fichier `sommet_du_flux.out`) :

| action, L, μ | n_c | zéro de c(n) − c(n − 1) | sommet parabolique du flux | n_c − sommet |
|---|---|---|---|---|
| (0 ; 0), 4, 1 | 4,940 | 4,932 | 4,432 | 0,51 |
| (0 ; 0), 5, 1 | 4,957 | 4,951 | 4,451 | 0,51 |
| (0,4 ; 0,05), 4, 1 | 5,820 | 5,811 | 5,311 | 0,51 |
| (0,4 ; 0,05), 4, 2 | 5,648 | 5,640 | 5,140 | 0,51 |
| (0 ; 0,05), 5, 1 | 5,853 | 5,844 | 5,344 | 0,51 |

Conséquences pour la suite du carnet : « le sommet reste à 5 » (436) est faux à la lettre (le sommet est vers 4,45, n_c vers 4,95) ; « son sommet suit sa moyenne » (436) est faux à la lettre (dans l'action du tome à L = 4, μ = 1 : sommet 5,31, valence moyenne 5,757, n_c 5,82). C'est n_c, et non le sommet, qui s'approche de la valence moyenne.

**E3 — juste.** Un 4-simplexe ouvert garde au moins un tétraèdre qu'il a posé, chaque tétraèdre présent a un auteur au plus ; donc ouverts ≤ N₃ et part fermée ≥ 1 − N₃/n₄. Vérifié sur mes tours (ouverts/N₃ entre 0,58 et 0,68). Mais la part fermée vaut 1 − (ouverts/N₃)·(N₃/n₄) : elle dépend de la taille du tissu **et** du nombre de mouvements acceptés, lequel dépend de μ, de l'action et du tirage (de 153 000 à 323 000 pour les mêmes 3·10⁶ pas à L = 4). « Elle mesure la durée du tour, non le tissu » est trop fort.

## 2. Le moteur, par mon propre code

**Construction.** Programme `moteur_independant.c`, écrit sans reprendre `x41_moteur_t3.py` (dont je n'ai lu que les définitions des mesures). Structures : matrice dense des valences d'arêtes, tableau dense triangle → deux sommets opposés, listes de triangles et d'arêtes pour les tirages, table de hachage tétraèdre → auteur. Générateur xoshiro256**, graines 101 à 103, 201 à 203, 301 à 308, 401 à 403.
Tirage : avec probabilité q, un 2→3 sur un **triangle** uniforme ; sinon un 3→2 sur une arête uniforme. Rapports de Hastings : 2→3, (1 − q)N₂/(q(N₁ + 1)) ; 3→2, qN₁/((1 − q)·2(N₃ − 1)). Légalité : arête complémentaire absente (2→3) ; n_e = 3 et triangle du lien absent (3→2). Barker r/(1 + r). J'ai fait tourner q = 1/3 (mon tirage), q = 1/2 et q = 2/3. q = 1/2 est le même tirage **en loi** que celui du pilote (chaque triangle a la probabilité 1/(2N₃)) ; q = 1/3 et 2/3 sont des tirages différents.

**Variété fermée.** Contrôle complet au départ, tous les 500 000 pas sur 24 tours (144 contrôles) et en fin de chacun des 108 tours : Euler nul, N₂ = 2N₃, chaque triangle dans deux tétraèdres présents, valence minimale 3, entourage de chaque sommet de caractéristique 2, somme des charges 12 en chaque sommet, cohérence entre toutes les structures. **Aucun échec.** (Je n'ai pas vérifié la connexité des entourages ; Euler 2 seul ne la garantit pas.)

**Indépendance de la loi stationnaire vis-à-vis du tirage.** Huit graines par q, L = 4, μ = 1 : N₃ moyen 1 313 ; 1 318 ; 1 319 (action pure) et 1 505 ; 1 513 ; 1 505 (action du tome) pour q = 1/3, 1/2, 2/3. Le rapport de Hastings est donc correct.

**Comparaison avec le carnet, action (0,4 ; 0,05), L = 4, 3·10⁶ pas (trois graines par q) :**

| μ | N₃ moyen (q = 1/3 / 1/2 / carnet) | N₁/N₀ | valence moyenne | n_c | ouverts à la fin | acceptés (q = 1/3 / 1/2 / carnet / tome) |
|---|---|---|---|---|---|---|
| 3 | 268,5 / 269,1 / 271 | 5,20 / 5,21 / 5,24 | 4,845 / 4,847 / 4,855 | 3,934 / 3,946 / 3,920 | 172 / 174 / 173 | 179 456 / 153 938 / 156 508 / 152 999 |
| 2 | 748 / 752 / 750 | 12,69 / 12,75 / 12,71 | 5,527 / 5,529 / 5,528 | 5,651 / 5,645 / 5,641 | 459 / 466 / 491 | 321 570 / 294 260 / 293 643 / 290 732 |
| 1 | 1 511 / 1 512 / 1 516 | 24,62 / 24,63 / 24,69 | 5,756 / 5,756 / 5,757 | 5,839 / 5,836 / 5,831 | 957 / 964 / 969 | 200 500 / 211 519 / 209 265 / 214 598 |

Délai médian (q = 1/3 / 1/2 / carnet / tome) : 1 644 / 1 887 / 1 895 / 1 870 ; 2 801 / 3 084 / 3 094 / 3 151 ; 7 322 / 6 941 / 6 970 / 6 831. Part fermée à q = 1/2 : 99,89 ; 99,84 ; 99,54 %.

**Action pure (0 ; 0), μ = 1** : L = 4, valence 5,722 et n_c 4,940 ± 0,004 (30 tours) ; carnet 5,72 et 4,93. L = 5 (6·10⁶ pas) : valence 5,855 et n_c 4,945 (q = 1/3), 4,970 (q = 1/2) ; carnet 5,85 et 4,95. **Accord.**

**L = 5, action du tome, 6·10⁶ pas** : N₁/N₀ 47,4 / 47,5 (carnet 47,6) ; 24,8 / 24,5 (carnet 25,0) ; 4,77 / 4,75 (carnet 4,75). n_c : 5,936 / 5,882 (carnet 5,899) à μ = 1 ; 5,854 / 5,824 (carnet 5,840) à μ = 2 ; 3,913 / 3,921 (carnet 3,915) à μ = 3. **Accord aux fluctuations près.**

**Ce que cela établit, et ce que cela n'établit pas.**
1. Le moteur du pilote est correct et sa loi stationnaire est retrouvée.
2. Le nombre de mouvements acceptés et le délai médian dépendent bien du tirage : à q = 1/3, ils s'écartent de ceux du tome de 7 à 17 %. L'accord à 2,5 % du pilote désigne donc un tirage équivalent en loi au sien, **parmi ceux essayés**. Il ne désigne pas « le » moteur du tome : le master décrit, pour son moteur de secteur, une « proposition uniforme sur les mouvements légaux, correction de Hastings n(T)/n(T′) » (citation reprise par le carnet lui-même en section 431), soit un tirage différent, que ni le pilote ni moi n'avons fait tourner.
3. **Les barres d'erreur de n_c sont sous-estimées.** Sur 30 tours à L = 4, μ = 1 (action du tome), l'écart type d'une graine à l'autre vaut 0,032 ; le carnet, avec trois graines, affiche ± 0,007 (écart type 0,011). Ma moyenne : 5,820 ± 0,006. L'écart au tome (5,757 ± 0,027) vaut 0,063 ± 0,028 : **il subsiste** (le point [OPEN] 6 est confirmé), mais il n'est pas « net » au sens où les ± du carnet le laissent croire. Deux de mes 30 graines donnent 5,747.
4. Un même effet touche mes propres groupes de trois graines : à L = 4, μ = 1, action pure, les graines 101 à 103 donnent 4,976 ± 0,006, les huit graines 301 à 308 donnent 4,930 ± 0,005. Trois graines ne suffisent pas à fixer n_c à mieux que 0,02 environ.

**Complément : le terme en b (hypothèse de la section 436).** μ = 1, q = 1/2, trois graines. α seul (0,4 ; 0) : n_c 4,931 (L = 4) et 4,971 (L = 5), comme l'action pure. b seul (0 ; 0,05) : n_c 5,765 et 5,853, comme l'action du tome. **Mon calcul soutient l'hypothèse** : c'est le terme en b qui déplace n_c de 4,95 vers 5,8. Le mécanisme proposé (« son sommet suit sa moyenne ») reste à corriger (voir section 1).

## 3. Les nombres (relecture des sorties par mon propre code)

Fichiers relus : `x41_moteur_t3_mesures.out`, `x41_prolongement_mesures.out`, `x41_tours_courts_mesures.out`, et les sorties de lecture (`x41_lecture_*.out`, `x41_ajout_*.out`, `x41_traversee_bilan.out`, `x41_series_*.out`). Relecture brute dans `x41_contre_audit/lecture_des_nombres_du_carnet.txt`.

**Contrôlés et exacts** (aux arrondis près) : la table du clic (434, les douze nombres) ; les rapports démolition/construction à L = 5 et les deux accords « à 0,03 près » ; les expositions (k = 50,0 à 50,8 ; 1,07 à 1,10) ; la table n_c du pilote (434) ; la table N₁/N₀ et les ρ (435) ; les exposants −2,96 et −2,90 ; « 81 % » des 2→3 refusés (0,809 des propositions) ; 26 à 30 % d'arêtes de valence 3 ; ouverts/N₃ = 0,61 à 0,65 et 0,62 à 0,68 ; 271 ; 750 ; 1 516 tétraèdres ; A2 (11,5 ; 13,2 ; 14,8 ; 0,52 à 0,64 % acceptés ; 7,00 à 7,03 ; 0,04 à 0,09 %) ; la section 436 entière (ρ, valences, n_c de l'action pure, n_c − n̄ = +0,031 et −0,025, les valeurs 3,9 et 3,81, la durée 6,12 ; 5,89 ; 5,88, les fenêtres 6,7 à 7,1, le compte depuis le début 5,909 ; 5,795 ; 6,082 ; 5,862) ; les deux tables et les pentes de la section 437 (12,5 ; 19,7 ; 36,9 ; exposants 1,07 et 0,95 ; dérives +7 % et +14 % ; aplatissement 1,78 ; corrélations 0,73 à 0,99) ; le gel à neuf (1 973 ; 4 076 ; 4 ; 72 ; 1 152 ; 8) ; les clauses U1 à U8, P1 à P4, D1 à D4, C1, T1 à T4, S1 à S3 dans leurs nombres ; Metropolis + 24 % ; « 95 % de sa taille » (dernier quart : 0,951 ; moyenne de la seconde moitié : 0,939).

**Écarts trouvés** (aucun ne change une conclusion) :
1. 434 : « Accord à 0,03 près en trois points » — le troisième point (L = 6, μ = 2) est à 0,031.
2. 434 : « 0,05 et 0,07 » — valeurs exactes 0,051 et 0,074.
3. 436 : l'écart à 6 « 0,160 » à L = 5, μ = 2 vient de la moyenne des trois graines (5,840), alors que l'exposant −3,1 vient des tours stationnaires (5,839, écart 0,161). Mélange de jeux de graines, sans effet.
4. 435 : la table annonce « trois graines » ; la case (μ = 2, L = 5) = 25,0 n'en compte que deux (les trois donnent 24,9).
5. 436 : « 5,88 à 12·10⁶ pas (trois graines) » — la sortie de durée en compte deux (5,8875) ; la valeur à trois graines (5,885) est celle de la section 434.
6. 436 : « n_c … vaut 3,9 » hors du régime condensé, mais l'action pure à μ = 3 donne 3,81 : écrire « 3,8 à 3,95 ».
7. 429, item 7 : deux autres scellés portent aussi une heure arrondie au-dessus de leur commit (« 8 h 38 » pour 8 h 37 min 28 s ; « 9 h 25 » pour 9 h 24 min 43 s). Écarts inférieurs à une minute ; à mentionner par symétrie.
8. 432 : l'identité de flux a été vérifiée sur trois tours (13, 24 et 16 classes), non deux.
9. Pièces : la liste omet le scellé `x41_le_point_de_traversee_prediction.txt` et le programme `x41_ajout_serie.py`.
10. Barres d'erreur de n_c : voir section 2, point 3.

## 4. Les citations

Programme `x41_contre_audit/citations.py`, sortie `citations.out`. La section 431 contient 19 passages entre guillemets ; l'un est le mot « exposition », il reste 18 citations. **17 sont des sous-chaînes exactes** du master V346 (espaces normalisés). La dix-huitième, « Le coureur T³ certifié », figure dans le master en capitales (« LE COUREUR T³ CERTIFIÉ ») : la phrase « Ces dix-huit citations sont des sous-chaînes exactes » est donc fausse d'une casse.
Attributions : les citations de la partie CCCXVI s'y trouvent bien (lignes 76496 à 76602). « Point gelé C2-PILOT » et la phrase sur Hastings sont ailleurs dans le master (vers les lignes 78290 à 78310), comme le carnet le dit.
**Nombres du tome** : la table de n_c (six valeurs et leurs ±), les deux suites de rapports, la table du clic, les expositions (10 843 166 ; 47 090 249) et les disparitions (88 467 ; 106 426) sont exacts.
**Ce que le carnet ne cite pas** : le tome écrit aussi « Ajustement libre de la limite : A = 6,095, exposant 2,044 ». Son propre ajustement libre ne donnait donc pas 6 ; c'est utile à la discussion de « 6 exactement ».

## 5. Les phrases trop fortes, et leur correction

1. **434 : « Le moteur de la session du tome est donc, à ce niveau de détail, celui-ci : action (0,4 ; 0,05), Barker. »**
Trop fort. L'action est bien discriminée (l'action pure ne condense pas à μ = 2). Le tirage ne l'est qu'entre les tirages essayés, et le master décrit pour son moteur de secteur un tirage uniforme sur les mouvements légaux, non essayé.
Correction : « Parmi les lectures essayées, seule l'action (0,4 ; 0,05) avec Barker et un tirage équivalent en loi au mien redonne les neuf comptes à 2,5 % près ; un autre tirage s'en écarte de 7 à 17 %. Le tirage uniforme sur les mouvements légaux, que le master décrit pour son moteur de secteur, n'a pas été essayé. »

2. **434, expositions (k = 50).** Correctement étiquetée [H]. Une seule réserve : k et la fenêtre sont tous deux tirés des nombres du tome ; l'accord porte sur la constance de k aux deux μ, non sur sa valeur. Garder la phrase telle quelle et ajouter : « k est déduit, non prédit. »

3. **435 : « La loi en L⁻³ du tome est celle de la valence moyenne d'un tissu condensé. »**
Trop fort. Le tome fit 6 − n_c, non 6 − n̄. À μ = 2, n_c − n̄ vaut +0,11 ; +0,08 ; +0,06 ; +0,03 pour L = 4 à 7 : n_c rejoint n̄, sans lui être égal. À μ = 1, l'exposant de 6 − n_c vaut −1,5, non −3. De plus, « c'est le plafond que le master annonce » : ρ vaut 0,75 et 0,38, non 1 ; c'est une fraction fixe du plafond.
Correction : « À μ = 2, la loi en L⁻³ du tome est compatible avec celle de la valence moyenne d'un tissu condensé (E0 et ρ constant), dont n_c se rapproche quand L croît. À μ = 1, elle n'est pas retrouvée. »

4. **436 : « C'est le terme en b de l'action, qui coupe les grandes valences et resserre la distribution : son sommet suit sa moyenne. »**
La première moitié est soutenue par mon calcul (b seul suffit ; α seul ne fait rien). La seconde est fausse à la lettre (section 1).
Correction : « C'est le terme en b (α seul laisse n_c à 4,95 ; b seul le porte à 5,8, contre-audit) : la distribution se resserre, et son point d'inversion, une demi-classe au-dessus du sommet du flux, approche la valence moyenne. » Même correction pour « le sommet reste à 5 » : « n_c reste près de 4,95 ».

5. **436 : « Le dépassement de 6 dans le tome vient de la fenêtre de comptage » (titre en gras)**, suivi de [H] et d'un écart de 0,072 qui fait tomber C1 à moitié. Le titre affirme une cause que le corps du texte ne donne que comme hypothèse ; la parenthèse peut aussi laisser croire que ChatGPT l'a dite. Il a seulement écrit que n_c « change nettement avec la durée d'observation ».
Correction : « Le dépassement de 6 dans le tome pourrait venir de la fenêtre de comptage [H]. »

6. **436 et 440 : « un seul point d'inversion dans chaque tour ».** La clause U4 est tombée (8 tours sur 54) ; même sur les classes peuplées, cela vaut pour 48 tours stationnaires sur 54.
Correction : « un seul point d'inversion sur les classes peuplées, dans les 48 tours stationnaires de A0 et A1 ».

7. **437 : « C'est l'allure d'un saut : une largeur qui se ferme en 1/N₀ » et « la pente en N₀ penche pour le saut ».**
Non étayé, pour deux raisons. (a) Du côté condensé, N₁/N₀ vaut ρ(N₀ − 1)/2 avec ρ à peu près fixe : une pente qui croît comme N₀ est donc attendue même pour une traversée de largeur fixe. Exprimées en ρ, les pentes valent 0,20 ; 0,18 ; 0,22 pour L = 5, 6, 7 : **aucun resserrement**. (b) Cette lecture des pentes a été ajoutée au programme après le scellé et après lecture des séries (le programme le dit et renvoie au carnet), mais le carnet ne le déclare pas. Elle relance la conclusion « saut » que le scellé attachait à S1 ou S2, alors que le carnet vient de juger ces clauses sans valeur.
Correction : « La pente de N₁/N₀ croît comme N₀, ce qu'impose déjà la condensation ; exprimée en ρ, elle ne change pas avec la taille. Lecture ajoutée après le scellé. Saut ou passage continu : non tranché. »

8. **437 : « un tissu à nombre d'arêtes fini n'existe qu'en un point de μ ».** Du côté dégonflé, N₁/N₀ reste fini (4,5 à 6) à toutes les tailles mesurées. Il décroît encore (5,24 ; 4,75 ; 4,53 à μ = 3), de moins en moins vite, et sa limite n'est pas mesurée.
Correction : « Du côté condensé, le nombre d'arêtes par sommet diverge avec la taille ; du côté dégonflé, il reste fini mais décroît encore aux tailles mesurées. Une plage à valeur fixe n'est pas observée. »
Lecture de la littérature : vérifiée pour Renken, Catterall et Kogut (titre « Phase structure of dynamical triangulation models in three dimensions » ; ligne de transitions qui semble du premier ordre, changement de comportement entre 2 et 4, point critique terminal donné comme l'explication la plus simple). Le carnet le rend fidèlement. Je n'ai pas pu ouvrir la page de Thorleifsson (accès refusé). Le terme de mesure de l'action du corpus porte sur les arêtes, celui de Renken et al. sur les sommets : « ressemblent » reste une analogie.

9. **440.**
- « Ses mesures sont reproductibles … C'est acquis. » Trop fort : n_c à (L = 4, μ = 1) n'est pas reproduit (écart 0,06 ± 0,03), et (L = 6, μ = 1) ne l'est que sous une hypothèse de fenêtre. Correction : « Sa table du clic, ses rapports à L = 5, ses expositions (sous une hypothèse) et quatre de ses six n_c sont reproduits par deux programmes indépendants ; deux n_c ne le sont pas. »
- « le clic à 99,5 – 99,9 % : c'est 1 − 0,63 N₃/n₄, la durée du tour ». Correction : « c'est 1 − 0,63 N₃/n₄ : le rapport entre la taille du tissu et le nombre de mouvements acceptés ».
- « deux régimes qui ne sont pas un espace » et « il n'y a pas d'espace où poser un atome ». Aucune dimension n'a été mesurée dans le régime dégonflé ; pour le régime condensé, ρ constant suffit à exclure un espace de dimension 3. Correction : « le régime condensé n'est pas un espace de dimension 3 ; la dimension du régime dégonflé n'a pas été mesurée ».
- « il se raidit comme un saut » : voir le point 7.
- « Le cycle … se retrouve tel quel dans chaque tour ». Le plancher est vrai par construction (E1) et l'inversion unique est générique (E2, et la section 432 le dit elle-même). Correction : « se retrouve dans chaque tour, mais par construction (E1) ou parce que tout flux à un seul sommet le donne (E2) : ce n'est pas une épreuve de la cosmogonie ».

10. **438 : « c'est une confirmation de X-40 par un second programme ».** Rien n'en est lisible. Correction : « ChatGPT annonce une confirmation de X-40 par un second programme ; elle n'est pas contrôlable ici. »

11. **431 : « Ces dix-huit citations sont des sous-chaînes exactes ».** Correction : « dix-sept … ; la dix-huitième diffère par la casse (titre en capitales dans le master) ».

**Échecs qui manquent à la section 429 :**
- la lecture des pentes (437) est postérieure au scellé et n'est pas déclarée telle ;
- les barres d'erreur de n_c (trois graines) sont trop étroites d'un facteur 3 environ, ce qui grossit le désaccord de la section 434 et les accords « à 0,002 près » ;
- « n_c est le sommet du flux » (E2) est faux d'une demi-classe, ce qui fausse deux phrases de la section 436 ;
- le tirage du master (uniforme sur les mouvements légaux) n'a pas été essayé, alors qu'il est cité ;
- une citation sur dix-huit n'est pas exacte (casse) ;
- la liste des pièces est incomplète (un scellé, un programme).

## 6. Ce que je n'ai pas contrôlé

- Aucun tour à L ≥ 6 (consigne) : je n'ai rien refait des sections 435 (L = 6, 7), 436 (L = 6, 7, la durée et le compte depuis le début), 437 (traversée, séries) ni du prolongement. Leurs nombres sont relus dans les sorties, non recalculés.
- Le tirage uniforme sur les mouvements légaux du master ; la règle de Metropolis ; l'action A2.
- La connexité des entourages de sommets dans mon contrôle de variété.
- Le gel à neuf (G1, G2) : relu dans la sortie, non recalculé ; `x40_etages.py` non lu.
- Le relevé des phrases de ChatGPT : non vérifiable ; je n'ai jugé que l'usage qu'en fait le carnet.
- La page arXiv de Thorleifsson (hep-lat/9807026) : non ouverte.
- Les heures du message d'étape à l'auteur (« 8 h 35 » pour 8 h 32) : invérifiables ici.
- Les scellés : j'ai vérifié leurs heures contre les commits, non le détail de chaque clause scellée contre son verdict, sauf pour S1 à S3 et T1 à T4.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.**
