# X-44, « le bain » — rapport de contre-audit indépendant

Contre-auditeur adverse, 1er décembre 2026. Pièces de travail : `calculs/x44_contre_audit/` (noyau recodé `ca_bain.c`, lanceurs `lance.sh`, `essai_signe.sh`, `essai_signe_long.sh`, scripts `champ_moyen.py`, `champ_moyen_coherence.py`, `resume.py` et leurs sorties `.out`). Aucun fichier existant n'a été modifié ; aucune commande git qui écrit.
Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN], [FAIL]. Rien ici ne porte sur la physique ni sur la cosmogonie : seulement sur la pièce X-44 et la lecture du pilote.

---

## 1. Échecs et désaccords

**D1. Le champ moyen de la section 5 du scellé n'est pas reproductible tel qu'écrit, et il est faux sur les états mesurés.**
- Aucun script n'a été versé. En balayant les choix non écrits (a = 0,047 ; 0,050 ; 0,054 2→3 acceptés par pas ; départs froids seuls ou froids et chauds ; interpolation linéaire ou logarithmique ; à L = 4 la solution tombe sous μ = 2,0, hors de la grille de X-41, donc extrapolation), j'obtiens (`champ_moyen.out`) :
  - demi-vie en pas : 13,5 à 15,0 ; 10,0 à 11,2 ; 6,9 à 7,8 (scellé : 13,5 ; 10,5 ; 7,3). Un seul de mes jeux (a = 0,050, froid, linéaire) donne 14,0 ; 10,6 ; 7,3. Le triplet du scellé est donc atteignable à peu près, non retrouvé exactement.
  - en balayages : 13,5 à 15,0 ; 16,2 à 18,2 ; 18,2 à 20,9 (scellé : 14 ; 17,6 ; 21,5). Le 21,5 à L = 6 n'est retrouvé (21,56) qu'avec la courbe du seul départ chaud et a = 0,054 (`champ_moyen_coherence.out`). Or ce point (L = 6, μ = 2,2) est celui que X-41 a déclaré non convergé (T2 : chaud/froid = 1,154).
  - Verdict : ces nombres dépendent de choix d'interpolation et de a, avec une dispersion de 7 à 15 %. [M] pour la dispersion.
- Plus grave : appliqué aux états **mesurés** (μ_eff = 3 − λ·⟨bain⟩ mesuré), le champ moyen sous-estime N₁/N₀ d'un facteur 1,29 à 3,5 (P3-L4 : 15,45 mesuré contre 10,7 d'équilibre à μ_eff = 2,095 ; P3-L5 : 11,98 contre 6,57 ; P4-L5 : 19,86 contre 9,01 ; P4-L6 : 23,04 contre 6,57). La fermeture « le bain agit comme un μ abaissé de λ·⟨bain⟩ » ne tient pas quantitativement ; l'accord des rapports (0,78 ; 0,54 contre 0,775 ; 0,555 mesurés) est en partie une compensation (le solveur utilise un bain par arête différent du bain mesuré). [M]

**D2. Une autre lecture du texte rend la colonne « acceptation » de l'auteur croissante avec λ, à volume presque inchangé : le signe du biais 3→2.** [H, trouvée après lecture de la cible, non scellée]
- Si −λ·B_e est lu comme un terme d'action (donc +λ·B_e dans le logarithme du rapport pour le 3→2), tout le reste inchangé, à L = 4, paliers, bain réparti, 4 graines × 27 M pas (`essai_signe_long.out`, `resume.out`) :

| λ | ⟨N₃⟩ (auteur) | ⟨bain⟩ (auteur) | acceptation (auteur) |
|---|---|---|---|
| 0,5 | 581,0 ± 0,2 (597,3 ; −2,7 %) | 1,711 (1,511 ; +13,2 %) | 0,1161 (0,103 ; +12,7 %) |
| 1 | 917,5 ± 0,4 (942,1 ; −2,6 %) | 1,127 (1,031 ; +9,3 %) | 0,1165 (0,108 ; +7,9 %) |
| 2 | 1251,6 ± 0,2 (1259,0 ; −0,6 %) | 0,882 (0,811 ; +8,8 %) | 0,1223 (0,112 ; +9,2 %) |

- L'acceptation monte avec λ (0,1161 → 0,1165 → 0,1223), comme chez l'auteur, au lieu de baisser (0,1032 → 0,0940 → 0,0778 dans la lecture du pilote). Aux tolérances scellées, cette variante passerait 8 nombres sur 9, dont les trois ⟨N₃⟩. Elle n'est pas « le noyau de l'auteur » : c'est une variante trouvée après coup, à sceller avant d'en dire plus. Elle surestime bain et acceptation d'environ 10 %.
- Sous cette variante, les conclusions qualitatives de la section 460 survivent (un départ par configuration) : rapports à L = 4 en pas 0,742 et 0,525 ; en balayages 1,253 et 1,418 (bandes P3 et P4 tenues).
- Le carnet (459) dit « Deux pistes [H] » : il en manque au moins une, concrète et testée.

**D3. P1 compte deux fois la même faute.** P2 est une identité (section 3) : à N₃ donné, ⟨bain⟩ ≈ 2·DEP·K·(acceptation/2)/N₁. Les nombres « bain » et « acceptation » ne sont donc pas indépendants (écarts −12,2/−12,7 % à λ = 1 ; −29,8/−30,1 % à λ = 2). Les « 9 nombres » valent environ 6 nombres indépendants, et la tolérance effective sur l'acceptation est celle du bain (10 %). La règle scellée est néanmoins appliquée à la lettre et correctement : 6/9 < 7, P1 tombe. Pas de désaccord sur le verdict.

**D4. « Sa propre table le vérifie » (458) n'est pas [T].** DEP·K a été choisi sur la colonne ⟨bain⟩ de l'auteur, avec ses colonnes N₃ et acceptation. Un paramètre pour trois points : deux degrés de liberté, résidus −2,1 ; −1,1 ; −0,8 % (avec une tendance). C'est une compatibilité [H], conditionnée à : acceptation comptée par pas, a = acceptation/2, ⟨T/N₁⟩ ≈ ⟨T⟩/⟨N₁⟩, N₁ = 64 + N₃. Et l'auteur a lui-même retiré la télémétrie de cette période (échantillonnage conditionné à l'admissibilité), ce qui touche aussi la colonne ⟨bain⟩ qui sert de cible.

**D5. « Cette auto-régulation est une dilution » (458) est trop fort.** Dans les tours du pilote eux-mêmes, le bain total baisse de 24 % entre λ = 0,5 et 2 (981,8 → 743,3) pendant que N₁ double (×1,98) : la baisse de ⟨bain⟩ (×0,38) est surtout une dilution, pas seulement. Le « bain total presque constant » (979 ; 1026 ; 1064) n'existe que dans l'arithmétique de la table de l'auteur, sous la lecture qui a échoué à P1.

**D6. Écart léger, témoin sans bain à L = 4.** Mes deux chaînes (100 M pas chacune) : ⟨N₃⟩ = 269,14 (erreur par blocs ≈ 0,25) ; pilote : 269,95 (deux départs, ESS 101 et 212, erreur ≈ 0,45) ; écart ≈ 1,6 σ. L'auteur : 269,63. Les deux sont à 0,2 % de l'auteur ; pas de faute, mais l'erreur du pilote n'est pas publiée.

**D7. Scellé : ce que git prouve et ne prouve pas.** `git log` confirme que 218b006 (13:58:28 +0100) contient le scellé, `x44_bain.c`, `x44_conduite.py` et `x44_essai_sans_bain.out`, et que ces trois fichiers n'ont pas changé jusqu'à 999db69 (14:22:07). Une date de commit est fixée par l'auteur du commit et ne prouve pas l'absence de tours antérieurs ; l'heure de poussée au dépôt distant n'est pas vérifiable sans réseau.

---

## 2. Revue de `x44_bain.c` (point 1)

Aucune faute trouvée. Contrôlé ligne à ligne contre la lecture :
- Hastings : N₂/(N₁+1) pour 2→3 (triangle uniforme, retour par arête uniforme) ; N₁/(2(N₃−1)) pour 3→2. Corrects.
- Variations d'action : face n → n−1 ; arêtes apex–face n → n+1 ; arête neuve 0 → 3 (−α·log 4 + b(3−d★)²) ; inverses pour 3→2. Correctes.
- Biais : +λ·sc·moyenne(B face) avant dépôt (2→3) ; −λ·sc·B_de (3→2). Conformes à la lecture.
- Dépôt : DEP/sc sur de, DEP/(3sc) sur chaque arête de face, St += 2DEP/sc. Répartition en tiers sur les arêtes ab, ac, bc, qui existent toutes. Bras témoin : St −= v, compté détruit. Corrects.
- Entrées périmées : la seule arête qui disparaît est de (3→2), remise à 0 avant le retrait ; une arête recréée part donc de 0. La renormalisation (sc < 1e-30) ne parcourt que les arêtes présentes ; c'est suffisant puisque les absentes valent 0. Mon noyau vérifie ces deux invariants à chaque création et chaque disparition d'arête (arrêt sinon) : jamais déclenché.
- Décroissance : paliers après le mouvement, à st % 1000 = 0 ; continue par facteur dstep ; mode 2 : DEC^(64/(1000·N₀)). La cadence ≡ 37 (mod 1000), premier avec 1000, balaie les phases.
- Mesure : ⟨bain⟩ = moyenne de T/N₁ (moyenne de rapports) ; acceptation = acceptés/pas de la fenêtre. Clés : qkey tient dans 32 bits jusqu'à L = 6 (216⁴ ≈ 2,2·10⁹), pas à L = 7 (non lancé).
- Contrôle croisé : à λ = 0, même graine (7), 4 M pas, `x44_bain.c` et `x41_contre_audit/moteur_independant.c` finissent dans le même état (N₃ = 278, N₁ = 342).
- Remarque (non fautive) : la boucle de recherche du lien d'une arête de valence 3 s'arrête au troisième sommet trouvé et ne détecterait pas un quatrième ; sans conséquence sur une variété valide (contrôle final tenu).

---

## 3. Ce que je confirme

**C1. Reproduction indépendante (point 2) [M].** Noyau écrit de zéro (`ca_bain.c` : pas de table de tétraèdres, générateur PCG32, action par f(n), graines 9101 à 9402), budgets doubles de ceux de `x44_productions.out` (champ « pas » et « rodage »). Erreur : écart-type entre graines / √n (4 graines, sauf mention).

| configuration | grandeur | contre-audit | pilote (x44_bilan) |
|---|---|---|---|
| (a) L = 4, λ = 1, paliers, réparti ; 4 × 27 M, rodage 3 M | ⟨N₃⟩ | 925,5 ± 0,8 | 924,86 |
| | ⟨bain⟩ | 0,9025 ± 0,0021 | 0,90512 |
| | acceptation | 0,09401 ± 0,00015 | 0,09424 |
| (b) L = 5, λ = 1, continu par pas ; 4 × 99 M, rodage 11 M | ⟨N₃⟩ | 1373,5 ± 0,8 | 1372,41 |
| | N₁/N₀ | 11,988 ± 0,007 | 11,979 |
| | ⟨bain⟩ | 0,5923 ± 0,0005 | 0,59298 |
| | acceptation | 0,09345 ± 0,00003 | 0,09348 |
| (c) L = 5, λ = 1, par balayage ; 4 × 162 M, rodage 18 M | ⟨N₃⟩ | 2362,6 ± 1,9 | 2358,02 (écart ≈ 1 σ combiné) |
| | N₁/N₀ | 19,901 ± 0,015 | 19,864 |
| | ⟨bain⟩ | 0,6695 ± 0,0012 | 0,67166 |
| | acceptation | 0,08982 ± 0,00009 | 0,08994 |

En plus (2 graines, erreurs sous-estimées) : λ = 0,5 et 2 à L = 4 (594,5 et 1244,4 contre 592,77 et 1242,19) ; bras témoin λ = 1 (631,0 contre 630,64) ; L = 6 continu (N₁/N₀ 8,592 contre 8,580) et par balayage (23,032 contre 23,038). Les rapports P3 et P4 de mes tours : 0,775 ; 0,556 et 1,287 ; 1,490 (dénominateur : mon L = 4 à paliers, identique au continu à L = 4 chez le pilote).

**C2. Bilan du bain (point 3) [T] pour l'identité, [M] pour sa vérification.**
- Continu (modes 1 et 2), q = facteur par pas, X_t = 1 si un 2→3 est accepté au pas t, bain réparti : T_t = q·(T_{t−1} + 2·DEP·X_t). En sommant sur n pas : ⟨T⟩ = 2·DEP·a·q/(1−q) + q·(T₀ − T_n)/(n(1−q)). C'est une identité comptable sur la fenêtre, sans hypothèse de stationnarité, au terme de bord près ; q/(1−q) = 1/(1−q) − 1 diffère de la formule du scellé d'une part sur 9 492.
- Paliers : avec un taux a indépendant de la phase et des mesures uniformes en phase, T₀ = DEC·(T₀ + 2000·DEP·a), et la moyenne sur les 1000 phases vaut T₀ + 999·DEP·a, soit 1000·(DEC/(1−DEC) + 1/2)·2·DEP·a à DEP·a près. Conditions exactes : bain conservé hors décroissance (bain réparti) ; dépôt exactement 2·DEP par 2→3 accepté ; phases de mesure uniformes (cadence première avec 1000) ; covariance entre taux d'acceptation et phase négligée (le bain y oscille de ±5 %) ; fenêtre longue devant K.
- Vérifié : 13 configurations du pilote, écart maximal 0,18 % (T0-L5) ; mes 39 chaînes à bain réparti (`tours.out`, `essai_signe_long.out`), écart maximal 0,11 %. Parce que c'est presque une identité, P2 contrôle le code, non une hypothèse physique. Le carnet devrait le dire.
- Conséquence T ≤ DEP·K : exacte (a ≤ 1/2 puisque le 2→3 est proposé une fois sur deux). [T]

**C3. Verdicts et nombres du carnet (point 5).** Chaque nombre des tables 459 et 460 est conforme à `x44_bilan.out` et `x44_ajout_lecture.out` : écarts −0,8/−1,8/−1,3 % ; bain −1,0/−12,2/−29,8 % ; acceptation +0,5/−12,7/−30,1 % ; bras témoin −35/−33/−19 % et −33/−26/−45 % ; témoin +0,12 % ; P2 « à 0,2 % » ; rapports 0,775/0,555 et 1,286/1,491 ; P5 11,90/29,38 ; μ − λ⟨bain⟩ 2,380/2,328/2,233/2,431 ; valences 5,61 à 5,74 ; distances 1,509/1,680/1,806, exposant 0,148 ; 40 voisins sur 124 et 46 sur 215 ; budgets 9,4 et 1,8 milliards de pas ; 16 pilotes, 32 chaînes ; écart des distances sans bain jusqu'à 13,25 %. Témoins de X-42 (0,3414 et 0,008) conformes à `x42_dimension_bilan.out` et au carnet de X-42. Les nombres de l'essai sans bain (scellé, §4) sont conformes à `x44_essai_sans_bain.out`.
- Citations : toutes les citations entre « » attribuées au master, dans le carnet et dans le scellé, sont des sous-chaînes exactes du master V346 (blancs ramenés à une espace). Deux remarques : « BATH-NESS-NUM : FAIL » est tronqué (le master ajoute « sur chaînes complètes ») ; les valeurs 2,38055 et 2,40407 sont, dans le master, celles de « μ_mean-flat », et le master précise « Le nom μ_flat est retiré : mean-flat n'est pas full-flat ». Le carnet dit « μ de valence plate » : formulation à corriger. La parole de l'auteur du 30 novembre n'est pas dans le master : non contrôlée.

**C4. Application de la règle P1 (point 6).** Conforme au scellé : 7 sur 9 exigés, dont les trois ⟨N₃⟩ ; 6 obtenus ; P1 tombe. Le bras témoin tombe partout (2 sur 9).

**C5. Indice faible [H].** À λ = 2 (L = 4), la part des propositions admissibles par pas vaut 0,2208 dans mon noyau. La télémétrie fautive de l'auteur avait 4 781 à 4 987 échantillons sur 22 500, soit 0,2125 à 0,2216, échantillonnage « conditionné à l'admissibilité combinatoire de la proposition ». Si ces chaînes étaient à λ = 2, la coïncidence soutient que la géométrie du régime à λ = 2 est la même. Ce n'est qu'un indice (une autre de ses chaînes : 9 916 sur 37 500, soit 0,264).

---

## 4. Phrases trop fortes et corrections proposées (point 7)

1. **456.6** « Il a prédit les rapports à quelques centièmes près » → « Le champ moyen, recalculé par le contre-audit, dépend de choix non écrits (13,5–15,0 ; 10,0–11,2 ; 6,9–7,8 en pas) ; sur les états mesurés, il sous-estime N₁/N₀ d'un facteur 1,3 à 3,5. Son accord sur les rapports est en partie une compensation. [H] »
2. **458** « Bilan du bain [T, pour un régime stationnaire] » → garder [T], mais avec les conditions de C2 ; préciser que c'est une identité comptable et que P2 contrôle le code.
3. **458** « Sa propre table le vérifie » → « Sa table est compatible, à 2 % près, avec un seul produit DEP·K ajusté sur cette même colonne (deux degrés de liberté) ; à condition que son acceptation soit comptée par pas. [H] »
4. **458** « Cette auto-régulation est une dilution. » → « Dans ma lecture, la baisse de ⟨bain⟩ est surtout une dilution. Dans mes tours, le bain total baisse aussi de 24 % entre λ = 0,5 et 2. [M pour mes tours ; H pour la table de l'auteur] »
5. **459** « sans aucun réglage sur eux » → « sans réglage direct ; DEP·K a été fixé à partir de ses colonnes N₃, acceptation et ⟨bain⟩ ».
6. **459** « Deux pistes [H] » → ajouter : « le signe du biais 3→2 (−λ·B_e lu comme terme d'action) : essayé après coup, 8 sur 9 aux tolérances scellées, acceptation croissante avec λ, volume à −2,7 % au plus ; à sceller [H] ».
7. **460** « il retourne vers le noyau d'équilibre quand L croît » → « N₁/N₀ décroît de 15,45 à 8,58 entre L = 4 et 6. À L = 6, il vaut encore 1,9 fois le témoin sans bain. Aucune limite n'est mesurée. »
8. **460** « avec la demi-vie comptée en balayages, le tissu reste retenu. […] Ni dilué, ni dense » → « N₁/N₀ croît : 15,45 ; 19,86 ; 23,04 (rapports 1,29 ; 1,49, le second à 0,01 du bord haut de la bande scellée). Trois tailles ne distinguent pas une saturation d'une croissance lente. « Retenu » reste [H]. » **« Retenu, ni dilué ni dense » n'est pas soutenu par trois tailles.** Il est soutenu par une borne de champ moyen (27) dont la fermeture échoue sur les états mesurés (D1).
9. **460** « un tissu dense aurait donné un rapport de 3,4 » → « si N₁/N₀ croissait comme N₀ (le régime dense de X-41, à μ = 2, donne 3,2 entre L = 4 et 6) ».
10. **460** « Lu après coup [H]… au voisinage du μ de valence plate » → nommer « μ_mean-flat », et ajouter : « à ce μ_eff, l'équilibre donnerait 1,6 à 3,5 fois moins d'arêtes que mesuré : la proximité numérique ne porte pas de sens établi ».
11. **461** « Sa phrase sur l'auto-régulation reçoit une forme exacte » → « reçoit une forme exacte dans ma lecture, qui a échoué à P1 ».
12. **461** « avec une demi-vie en pas, le tissu gonflé ne se maintient pas quand la taille croît » → « se réduit entre L = 4 et 6 ».
13. **461** « le bain retient le tissu […] pour toute une plage de λ » → « pour λ = 0,5 ; 1 ; 2 à L = 5, et λ = 1 seul à L = 6 [H] ». « Aucun réglage » ne vaut pas ici : λ, DEP, DEC et le choix pas/balayage sont des réglages.
14. **462 / Pièces** « poussé avant tout tour avec bain » → « commité à 13 h 58 min 28 s avec le noyau et la conduite, inchangés depuis ; la date de commit ne prouve pas l'absence de tours antérieurs ».

---

## 5. Ce que je n'ai pas contrôlé

- La recherche « 1 167 fichiers de code » de l'auteur (non refaite), et la parole de l'auteur du 30 novembre.
- Les pilotes (temps propres) : je n'ai pas refait les pilotes ; j'ai pris des budgets doubles sans pilote propre. Mes erreurs à 2 graines sont sous-estimées.
- Les distances moyennes (non recodées) ; P5 (non rejoué) ; les départs chauds (tous mes départs sont froids).
- La variante de signe (D2) n'a qu'un départ par taille à L = 5 et 6, et n'est pas scellée.
- L'hypothèse « acceptation comptée par proposition admissible » : chez moi, acceptés/admissibles vaut 0,301 ; 0,319 ; 0,352 à λ = 0,5 ; 1 ; 2, croissant mais environ trois fois la colonne de l'auteur, et 0,203 à λ = 0 contre 0,051. Elle ne rend pas sa table telle quelle ; non poussée plus loin. [OPEN]
- Le protocole que ChatGPT dit avoir scellé : non lu.

Reproduction : dans `calculs/x44_contre_audit/`, `gcc -O2 -o ca_bain_exe ca_bain.c -lm`, puis `sh lance.sh > tours.out`, `sh essai_signe_long.sh > essai_signe_long.out`, `python3 resume.py`, `python3 champ_moyen.py`, `python3 champ_moyen_coherence.py`. Durée de `lance.sh` : environ 7 minutes sur deux cœurs.
