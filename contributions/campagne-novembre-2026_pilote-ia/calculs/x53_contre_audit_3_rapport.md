# X-53 — contre-audit, troisième passe : partie C, contrôle des rayons, carnet récrit

Contre-auditeur, seconde instance. Aucune requête web. Mes programmes sont dans `calculs/x53_contre_audit/` et tournent tous en `python3 -I`. Ils n'importent aucun programme du pilote ; ils ne réutilisent que mon moteur `ca_b.py` (trame, topologie, angles dièdres par Cayley–Menger) :

- `ca_c.py` : partie C, points 1 (a) à (e), et angles du tétraèdre de Kuhn ;
- `ca_c_suite.py` : le graphe distingue-t-il les deux classes de fils de soutien 4 ? Minima le long des familles ;
- `ca_triangles.py` : triangles du graphe contre soutien ;
- `ca_echelles.py` : autres rayons, autre centre de carte.

Scellé : le commit 0b5cc19 (12 décembre, 12 h 40 min 14 s) ne contient que `x53_la_loi_du_soutien_sur_la_trame_prediction.txt`. Il est bien antérieur au programme.

## 1. Corrections, de la plus grave à la moins grave

**C1. § 565, § 566, § 568 (2), titre de la partie C : le t_e du master n'est pas le soutien d'un fil de Delaunay.**
Le master écrit, en CX.3 : « Les tétraèdres exclus sont plus chargés (⟨t_e⟩ 2,86 vs 2,60) ». Sur une triangulation fermée de variété de dimension 3 (la Delaunay périodique, CW.1), tout fil est entouré d'au moins trois tétraèdres. Il appartient donc à au moins trois triangles du complexe, et à au moins autant de triangles du graphe de Delaunay. Une moyenne de 2,6 est donc impossible pour le soutien comme pour les triangles de Delaunay. CX.2 ne définit t_e que par « f(t_e) (viabilité ; … plus de triangles ⟹ plus court) ».

Ma lecture [E, inférence] : t_e compte les triangles du graphe du Blob, celui de la viabilité (« action locale Σf(t_e) »), et non ceux de Delaunay ; Delaunay ne fournit que la combinatoire.

Sur la trame, il n'y a qu'un graphe. Le nombre de triangles qui contiennent un fil intérieur y est exactement son soutien : `ca_triangles.out`, 420 fils au battement 9 et 4040 au battement 12, sans exception. Le transport est donc une hypothèse du pilote, raisonnable mais non écrite par le master. Les κ ne sont pas comparables : sur Delaunay, ⟨t_e⟩ vaut environ 2,6 à 2,9 ; sur la trame, le soutien vaut 4 à 8, et f dépend de κt.

- Titre proposé : « Partie C — une loi du soutien sur la trame, par analogie avec CX.2 ».
- § 565, phrase fautive : « Sur la trame, le nombre de triangles qui contiennent un fil intérieur est son soutien : le nombre de cellules autour de lui. »
  Phrase proposée : « Sur la trame, le nombre de triangles du graphe qui contiennent un fil intérieur est son soutien. Sur Delaunay, le t_e du master n'est pas le soutien : sa moyenne, 2,6 à 2,9 (CX.3), est sous 3, le plus petit soutien possible. Il compte vraisemblablement les triangles du graphe du Blob [E]. Porter la loi sur la trame en prenant t_e = soutien est mon hypothèse [H]. »
- § 565, phrase fautive : « à des κ trois à huit fois plus petits que sur Delaunay ».
  Phrase proposée : « à des κ qu'on ne peut pas comparer à ceux du master, t_e n'ayant pas le même sens ni les mêmes valeurs ».
- § 566, phrase fautive : « La loi de CX.2 ne se transporte donc pas telle quelle de Delaunay à la trame. »
  Phrase proposée : « Une loi du seul soutien, qui est la lecture la plus directe de CX.2 sur la trame, n'y donne pas une géométrie lisse. »
- § 568 (2) : formuler la question à l'auteur avec la précision de C2 ci-dessous.

**C2. § 566, « Où le plat se lit », et § 568 (2) : le graphe seul distingue les deux classes de soutien 4. L'alternative « soutien ou généalogie » est donc fausse.**
`ca_c_suite.out`, battements 12 et 15. Les couples de degrés des deux bouts sont :
- fils de grille de soutien 4 : {(7, 7), (7, 10), (10, 10)} ;
- diagonales de face de soutien 4 : {(5, 17), (5, 26), (7, 9), (7, 11), (7, 17), (7, 26), (9, 10), (10, 11), (10, 17), (10, 26)}.

Les deux ensembles sont disjoints. Une loi lue sur le graphe, avec le soutien et les degrés des bouts, redonne donc exactement la réalisation plate sur tous les fils intérieurs :
- longueur 1 pour un fil de soutien 8 ;
- longueur 1 ou √2 pour un fil de soutien 4, selon les degrés ;
- longueur √3 pour un fil de soutien 6.

Ce que la partie C exclut, c'est une loi du seul soutien.
- Phrase fautive : « C'est une lecture sur la généalogie, pas sur le soutien. Est-ce encore lire la géométrie sur le graphe, au sens de l'auteur ? La question lui revient. »
- Phrase proposée : « Cette place se lit aussi sur le graphe : aux battements 12 et 15, les degrés des deux bouts séparent sans exception les fils de grille des diagonales de même soutien (contre-auditeur). Une loi lue sur le graphe, du soutien et des degrés, donne donc le plat ; une loi du seul soutien ne le peut pas. Quelle loi du graphe l'auteur retient-il ? La question lui revient. »
- § 568 (2), phrase proposée : « la longueur d'un fil se lit-elle sur le seul nombre de triangles qui le contiennent, ou sur d'autres traits du graphe (degrés des bouts) ? »

**C3. § 564 : « l'écart ne dépasse pas 0,000232, partout où je l'ai mesuré » est démenti par le propre contrôle des rayons du pilote.**
Sur des blocs de 48 cellules, `x53_regge_echelles.out` donne :
- au battement 15 : 6,79 × 10⁻⁴ (sphère de rayon 1), 7,56 × 10⁻⁴ (hyperbolique de rayon 1,2), 4,07 × 10⁻⁴ (hyperbolique, carte centrée sur un sommet) ;
- au battement 18 : 2,78 × 10⁻⁴ (hyperbolique de rayon 1,2).

- Phrase proposée : « Dès que la région est un bloc de 48 cellules, l'écart ne dépasse pas 0,000232 dans les cartes de rayon 2 centrées sur le barycentre : 0,000204 au plus sur la sphère et l'hyperbolique, 0,000232 en sphère fois droite, jusqu'à 0,727 du centre. Avec d'autres rayons et un autre centre, il atteint 7,6 × 10⁻⁴ au battement 15 et 2,8 × 10⁻⁴ au battement 18 (ci-dessous). »

**C4. Limite 7 (d), § 565, § 566, § 570 : le minimum est 83,42°, pas 83,6°.**
La recherche du pilote s'arrête 0,16° au-dessus du minimum. Raffiné, il vaut 83,4240°, en f(8)/f(4) = 0,57318 et f(6)/f(4) = 0,91611 (volume 0,047). Les déficits y sont +83,42° (soutien 8), +83,42° (grille, soutien 4), −32,47° (diagonale, soutien 4), −83,42° (soutien 6). Trois classes sont à égalité, ce qui est la signature d'un vrai minimax. Le verdict de S3 ne change pas.

Près du bord du domaine d'existence, rien de mieux : sans seuil de volume, le meilleur parmi les tétraèdres de volume ≤ 0,03 est 151,9° ; de volume ≤ 0,01, 243,4°. Le seuil du pilote n'écarte rien d'utile.
- § 565, phrase proposée : « un plus grand déficit de 83,4° au mieux, avec +83,4°, +83,4°, −32,5° et −83,4° selon la classe de fil ». Écrire « 83,4° » dans la limite 7 (d) et au § 570, et « 83° » au § 566.

**C5. § 565, § 566 et sortie du pilote : « à toute échelle », « à tout battement multiple de 3 ».**
S1 n'est vérifiée qu'aux battements 9, 12 et 15. L'extension est plausible, par l'autosimilarité de la bissection tous les trois battements, mais elle n'est pas démontrée dans le carnet.
- Phrase proposée (§ 565) : « Sous une loi du soutien, toutes les cellules dont les six fils sont intérieurs sont égales, aux battements 9, 12 et 15. Leurs déficits n'y dépendent pas de la maille. » Au § 566 : « 83° de déficit au mieux, aux battements 9, 12 et 15 ».

**C6. § 558 et § 571 : LHAASO, je retire ma réserve de la passe 2.**
Mon doute venait de bornes par temps de vol, que j'avais en mémoire ; il ne valait pas pour ce canal. Pour la désintégration du photon (γ → e⁺e⁻, photon supraluminique, second ordre), la cinématique impose E_LV ≳ E²/(2 m_e). À 3,7 PeV, cela fait environ 1,3 × 10²⁵ eV, soit 1 × 10⁻³ masse de Planck, ou 5 × 10⁻³ masse de Planck réduite, avant les facteurs de convention. C'est l'ordre de grandeur du résumé. Ta rédaction avec [R, à relire dans l'article] me convient ; c'est la mention de ma réserve qu'il faut changer.
- Phrase fautive : « Le contre-auditeur, de mémoire, juge ce chiffre trop fort ; je l'ai relu sur la page du résumé, il y est. »
- Phrase proposée : « Le contre-auditeur avait mis ce chiffre en doute, de mémoire, en pensant aux bornes par temps de vol. Il retire sa réserve : pour la désintégration du photon, le seuil cinématique E²/(2 m_e) donne cet ordre de grandeur à 3,7 PeV. »
- § 571 : remplacer « le contre-auditeur la jugeait de mémoire trop forte, je l'ai relue sur la page du résumé » par « le contre-auditeur, qui la jugeait de mémoire trop forte, a retiré sa réserve en passe 3 ».

**C7. § 566 : « ne dit rien, à lui seul, des déficits locaux » est trop fort.**
Le calcul montre qu'une moyenne nulle n'empêche pas des déficits locaux de 160°. Il ne montre pas qu'elle ne dit rien.
- Phrase proposée : « Le changement de signe que le master mesure ne garantit pas, à lui seul, des déficits locaux petits. »

**C8. § 562 : attribution de la citation de CX.1.**
« j’importais la métrique euclidienne là où le corpus lit la géométrie sur le graphe » est l'aveu du rédacteur du tome. Les mots de l'auteur sont « le substrat n’interdit rien ».
- Phrase proposée : « L'auteur y corrige le rédacteur du tome (« le substrat n’interdit rien »), qui écrit : « j’importais la métrique euclidienne là où le corpus lit la géométrie sur le graphe ». »

**C9. § 558, lignes V6 et V2, et § 565 : trois omissions envers le master.**
(a) V6 cite la réserve de EL, mais pas la phrase qui la suit : « La contribution propre du Blob n’est aucun d’eux — c’est qu’il DÉRIVE le groupe là où les GUT le postulent. » Il faut la donner, avec son statut (« T-E appliqué à des groupes dérivés »).
(b) V2 : la courbure localisée de CZ.2 est obtenue dans la construction 4D, avec une impulsion imposée et sur une seule couche (réserves du master). La courbure localisée en 3D est en CY.1. Proposé : « courbure localisée par une impulsion de matière imposée (CY.1 en 3D ; CZ.2 dans la construction 4D, une couche) ».
(c) § 565 : sur Delaunay, une part des tétraèdres n'est pas réalisable (CX.3 ; violations des inégalités triangulaires < 3,4 % à κ*). Sur la trame, le tétraèdre type existe sur tout le domaine balayé. C'est une différence de plus entre les deux objets, à nommer.

**C10. § 565, contrôle sur la trame entière : les longueurs y sont données par la place, pas par le soutien.**
Le programme du pilote (C5) attribue à chaque fil la longueur de sa place dans le motif, fils de bord compris. Il vérifie qu'aucun fil ne reçoit deux longueurs. Sur les fils intérieurs, c'est la loi du soutien ; sur les fils de bord, non. Le résultat est juste : mon `ca_c.out` (e), avec la loi du soutien restreinte aux cellules aux six fils intérieurs, donne aussi 8,9 × 10⁻¹⁶ radian.
- Ajout proposé : « (longueurs données par la place du fil dans sa cellule, qui coïncide avec la loi du soutien sur les fils intérieurs) ».

## 2. Le raisonnement du scellé et du § 565 (question 2)

C'est une preuve complète, sous S1, et elle ne suppose rien à tort.

1. Dans `ca_c.out` (a), sur toutes les cellules, y compris celles qui touchent le bord, chaque fil intérieur n'est vu qu'à une seule classe de place, aux battements 9, 12 et 15 :
   - battement 12 : 784 fils de soutien 8 (classe x0x1/x2x3), 896 fils de grille de soutien 4 (x1x2), 1800 diagonales de soutien 4 (x0x2/x1x3), 560 fils de soutien 6 (x0x3) ;
   - battement 15 : respectivement 7200, 7680, 15 376 et 4960.
2. Les places x0x1 et x2x3 ont le même angle dièdre, par la symétrie x0 ↔ x3, x1 ↔ x2, qui conserve les longueurs de la cellule type.
3. Des déficits nuls imposent donc les six angles dièdres. Les angles dièdres d'un tétraèdre non dégénéré le fixent à similitude près (matrice de Gram des normales).
4. J'ai recalculé les angles du tétraèdre de Kuhn, dans l'ordre (x0x1, x0x2, x0x3, x1x2, x1x3, x2x3) : 45°, 90°, 60°, 90°, 90°, 45°. Ses longueurs 1, √2, √3, 1, √2, 1 donnent 1 à x1x2 et √2 à x0x2, deux fils de même soutien : contradiction.

Seule réserve : la preuve vaut là où S1 est vérifiée (voir C5).

## 3. Ce qui est vérifié

**Partie C, recalculée avec mon code.**
- S1 : 124, 2196 et 24 388 cellules, motif (8, 4, 6, 4, 4, 8) sans exception.
- Fils égaux : +77,88°, −63,17°, −204,23°.
- Familles du master :

| Famille | Changement de signe | Plus grand déficit à ce κ | Minimum le long de la famille |
|---|---|---|---|
| 1/(1+κt) | κ = 0,01762 | 159,05° | 85,13° |
| exp(−κt) | κ = 0,01598 | 158,87° | 84,72° (le pilote écrit 84,8°, pas de 0,001 : arrondi admissible) |
| (1+t)^(−κ) | κ = 0,10656 | 160,47° | 87,81° |

- Contrôle sur la trame entière : 8,9 × 10⁻¹⁶ radian, effectifs 784, 896, 1800 et 560.

**Rayons et centres.** `ca_echelles.out` redonne à toutes les décimales imprimées les quatre lignes demandées, aux battements 15 et 18 et aux côtés 1/16 et 1/32 :
- sphère de rayon 1 ;
- hyperbolique de rayon 1,2 ;
- sphère, carte centrée sur le sommet (0, 0, 0) ;
- hyperbolique, carte centrée sur le sommet (0, 0, 0).

Les rapports de décroissance sont 3,992, 4,016, 3,998 et 4,014, d'où « 3,99 à 4,02 ». Plus grand écart au battement 18 : 2,78 × 10⁻⁴. Distance maximale : 1,545.

**Comptes.** « dix-huit attentes tenues, un pari faux » : E1 à E6, K1 à K6, S1 à S6 font dix-huit ; S7 est sans attente ; le pari de S3 est faux. Le compte est juste.

**Master.** Les attributions suivantes sont exactes :
- CW.1 et la citation « Le no-go fermionique était une propriété du complexe, pas du Blob. » ;
- CX.1, CX.2 (trois familles, κ* = 0,140 ; 0,105 ; 0,300) ;
- CZ.2 ;
- EL, « tous ces calculs sont du Pati–Salam de manuel » (coupé par un saut de ligne dans le texte extrait) ;
- le spineur nécessaire, « absent du Blob nu » ;
- le mur de Lorentz (Tome V297, Partie CCXXVI, CT.5 : « une théorie discrète sans criticité prédit une brisure de Lorentz à l’échelle du réseau » ; le carnet paraphrase « sans point critique », sans guillemets, ce qui est acceptable) ;
- la fermeture du 3 juillet (V248) et la citation « CMS exige une triangulation de variété fat ; … par définition du Rips dense) » ;
- « le substrat n’interdit rien ».

**Corpus.** La citation de X-51 et les deux citations de C-154c (ligne du VERROUILLAGE) sont exactes.

**Corrections de la passe 2.** Toutes sont appliquées comme je les voulais, sauf C3 (LHAASO), où l'erreur était la mienne (C6 ci-dessus).

**Limite 2.** Elle dit nettement l'erreur : trois faits manqués, l'origine de la découverte et le geste corrigé par l'auteur. Il faudrait y ajouter la lecture de t_e (C1).

## 4. Mémoire

Aucune information nouvelle sur l'auteur ou le projet n'est à retenir.
