# X-46 — Contre-audit indépendant

**Contre-auditeur : une seconde instance de Claude, sans accès à la séance de septembre.** 1er décembre 2026.
Pièces auditées : carnet X-46 (sections 469 à 473 et 476), scellé `x46_le_coureur_du_tome_V343_prediction.txt`, relevé `relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md`, programmes et sorties `x46_*`.
Mes scripts et sorties : `calculs/x46_contre_audit/` (`ca_bilan.py/.out`, `ca_mesures.py/.out`, `ca_mesures_s3c.out`, `ca_tours.sh`, `ca_tours_*.out`, `ca_rejeu.out`, `ca_rejeu_commandes.txt`, `ca_test_lecture_tronquee.out`). Aucun binaire ni source de l'auteur n'y est versé. Calcul total : environ 14 minutes sur un cœur.

Scellé : `git diff 4e14161 HEAD` est vide pour le scellé, `x46_coureur.c`, `x46_conduite.py` et le relevé ; aucune modification locale. Les binaires de l'auteur ont été compilés à 18 h 36 et le rejeu écrit à 18 h 38 et 18 h 45, après le commit du scellé (18 h 33 min 51 s).

---

## A. Erreurs et phrases à corriger (les plus graves d'abord)

**1. Section 473 : « Ni la lecture, ni le moteur : la durée. » Faux d'après le carnet lui-même.** Le 5,831 de X-41 était une lecture « bilan » (scellé, section 1). Or la clause S5 montre qu'à (L = 4, μ = 1) la lecture du tome est sous la lecture « bilan » de 0,013 (tours longs) à 0,015 (tours à 2 M) (`ca_bilan.out`, section 4). L'écart 5,757 − 5,831 = −0,074 se partage donc ainsi : durée −0,054 ± 0,008 ; lecture −0,013 à −0,015 ; tirage de trois graines −0,019 ± 0,027.
Phrase proposée : « Le 5,757 du tome à (L = 4, μ = 1) est ce que donne son protocole de 2 000 000 de pas (5,777 ± 0,007 chez moi). L'écart à mon 5,831 de X-41 vient surtout de la durée (−0,054 ± 0,008). La lecture y prend une part (−0,013 à −0,015 : la lecture du tome est plus basse que ma lecture « bilan »), et le tirage de trois graines aussi (−0,019 ± 0,027). Je n'ai décelé aucun écart dû au moteur. »

**2. Section 473 : deux actions décrites comme faites ne le sont pas.**
- « Quatre de ses phrases sont marquées à leur place. » Le carnet X-41 n'a pas changé depuis le commit `f9d0f9c` (13 h 20) et ne contient aucune marque « X-46 ».
- « La ligne C14 et la section 4 reçoivent une note entre crochets. » `VALIDATION_DE_LA_COSMOGONIE.md` n'a pas changé depuis `eb541b3` (16 h 06) et ne contient aucune mention de X-46.

Correction : faire ces marques, ou écrire « seront marquées » et « recevront ».

**3. Section 471 : « Les nombres du tome V343 sont ceux de ces programmes, et ils se rejouent à l'identique. » C'est trop fort.** Les sections du tome se répartissent ainsi (master, lignes 88023 à 88278) :

| Section du tome | Contenu | Statut au rejeu |
|---|---|---|
| 3 | calcification | 7 entiers rejoués ; les « 322 millions » sont une somme |
| 4 | table de n_c | 6 moyennes rejouées par 18 valeurs |
| 6 | clic | 11 entiers et 3 pourcentages rejoués |
| 4 | les rapports du cycle à L = 5 | rejoués seulement hors scellé |
| 4 | la pente, 24,28, R², A = 6,095, l'exposant 2,044, le résidu | ne sont pas rejoués ; ils se recalculent à partir des trois moyennes publiées (voir point 9) |
| 7 | anisotropie d'Albanese, neuf nombres | aucun programme de cette famille, rien n'est rejoué |
| 8 | stabilisateur G₁₂ | aucun programme de cette famille, rien n'est rejoué |
| 9 | horloges : 39 types, 96 canaux, 9,0 à 30,2, z = 2,000000 | aucun programme de cette famille, rien n'est rejoué |
| 10 | rétractations : 0,0274, 0,0283, 0,026577, 0,0085 | aucun programme de cette famille, rien n'est rejoué |

Phrase proposée : « Les nombres des sections 3, 4 et 6 du tome V343 (calcification, table de n_c, clic) sont ceux de ces programmes et se rejouent à l'identique. Ceux des sections 7 à 10 (anisotropie d'Albanese, stabilisateur, horloges, rétractations) ne viennent pas de ces programmes et ne sont pas rejoués. »

Dernière phrase de la section 471, « Il établit que le relevé décrit bien ce qui a produit le tome », à remplacer par : « Il établit que ma reconstruction reproduit au chiffre près les nombres publiés de ces trois sections. Que cette reconstruction soit le texte même de la séance, seul l'auteur peut le vérifier. »

**4. Section 472, clause S3 : « Au même protocole, les deux programmes font la même loi. » La mesure ne peut pas établir cela.**
- **Puissance de la clause S3.** Si les deux programmes font la même loi, la moyenne des six écarts a un écart type de 0,0076. La bande ±0,03 vaut donc ±3,9 σ. Chaque écart a un écart type de 0,012 à 0,023, et la borne 0,08 vaut 2,9 à 5,6 σ (`ca_bilan.out`, section 1). La clause ne verrait un décalage de 0,03 qu'une fois sur deux environ.
- **Mon test à deux échantillons.** J'ai lancé le programme de l'auteur sur 24 graines à moi (101 à 124), contre les 24 graines du pilote, à 2 M pas (`ca_mesures.out`, partie A). Écart (cyc2 − pilote) :

| Cellule | Écart cyc2 − pilote | t | p par permutation |
|---|---|---|---|
| (4, 1) | +0,012 ± 0,011 | 1,14 | 0,26 |
| (4, 2) | +0,010 ± 0,005 | 1,92 | 0,06 |
| (5, 1) | +0,001 ± 0,012 | 0,12 | 0,91 |
| (6, 1) | +0,001 ± 0,013 | 0,05 | 0,96 |

- **Le cas (4, 2), refait.** J'ai ajouté 24 graines de chaque côté, avec une règle fixée avant le tour : sous 2 σ, l'écart est tenu pour du hasard. Résultat sur 48 graines contre 48 : +0,004 ± 0,004 (t = 1,0) (`ca_mesures_s3c.out`).
- **Aux durées longues.** À 24 M pas, L = 4 : +0,008 ± 0,004 (5 graines de l'auteur contre 6 du pilote). À 20 M pas, L = 6 : −0,004 ± 0,008 (7 graines de l'auteur contre 6) (`ca_mesures.out`, partie B).
- **Écarts minimaux détectables** (puissance 80 %, seuil 5 %) : 0,011 à (4, 2) sur 48 + 48 graines ; 0,030 à 0,037 dans les trois autres cellules.
- **Lecture des codes, ligne à ligne.** Les deux programmes font la même chaîne sur une variété fermée : même tirage du type, même tirage uniforme du triangle ou de l'arête, même ΔS, même acceptation logistique. Leurs facteurs de proposition sont égaux par N₂ = 2N₃ et N₁ = N₀ + N₃. Le pilote remplace certains refus de l'auteur par des tests équivalents sur une variété fermée : « l'arête de n'existe pas » vaut « aucun des trois tétraèdres à créer n'existe » ; « le triangle du lien n'existe pas » vaut « aucun des deux tétraèdres à créer n'existe ». Il omet les refus impossibles sur une variété fermée : x = y, et des tétraèdres autour de l'arête autres que ceux attendus. La fenêtre, le relevé tous les 50 pas avant le mouvement, les comptes à la valence d'avant et la lecture de n_c sont identiques. Seuls le générateur et la numérotation des sommets du germe diffèrent ; ni l'un ni l'autre ne change la loi.

Phrase proposée : « S3 tient. Les deux sources font la même chaîne (lecture ligne à ligne). Mesurés au même protocole, ils ne diffèrent pas de façon décelable : moins de 0,011 à (L = 4, μ = 2) et moins de 0,03 à 0,04 ailleurs (contre-audit). »

**5. Section 472, clause S1 : « Chaque moyenne du tome est un tirage ordinaire de son protocole. »** Phrase proposée : « Chaque moyenne du tome est à moins de 1,3 écart type de la mienne (0,90 ; 0,69 ; 1,25 ; 1,12 ; 0,00 ; 0,34 ; le seuil scellé est 3). » Ce test emploie l'écart type du pilote pour les graines de l'auteur : il suppose S3.

**6. « 7,0 % » (échec 5, table des durées longues de la section 472, `x46_ajout_pente.py` ligne 24) : ce nombre ne vient d'aucun programme.** La croissance de N₃ (moyenne de fenêtre) entre 10 et 20 M pas à (L = 6, μ = 2) vaut **+7,47 %** (`ca_bilan.out`, section 2). Le 7,0 correspond à (long − court)/long = 6,95 %, une autre convention que « grossit de ». Les colonnes « tissu au doublement » et « part du tissu » ne figurent dans aucune sortie versée du pilote ; je les recalcule toutes : +0,30 ; +0,08 ; +0,55 ; +1,08 ; +1,79 ; +7,47 % et 98,82 ; 97,94 ; 95,95 ; 85,03 ; 85,02 ; 60,57 %. Corriger « 7,0 % » en « 7,5 % » dans l'échec 5, dans la table et dans le rappel de `x46_ajout_pente.py`, et citer la sortie.

**7. « Part du tissu atteinte à 2 000 000 de pas » (en-tête de table) et, en section 473, « prise dans un tissu qui n'a pas atteint sa taille : 98 à 99 % … 61 à 85 % ».** Ces nombres sont des moyennes sur la fenêtre [400 000 ; 2 000 000], pas la taille atteinte à 2 M pas. Sur mes graines, à L = 6 et μ = 1, la moyenne de la fenêtre vaut 84,95 % de la fenêtre longue, et la taille en fin de tour à 2 M vaut 93,33 %. À L = 4 : 98,70 % et 99,08 % (`ca_mesures.out`, partie B). En-tête proposé : « taille moyenne du tissu dans la fenêtre du tome, rapportée à celle de la fenêtre longue ».

**8. Les barres d'erreur des durées longues (section 472, deux tables).**
- **Les tables ne sont pas corrigées.** L'échec 6 dit les barres « trop étroites », mais elles restent s/√6 et sont lues comme des écarts types normaux. Or six graines donnent 5 degrés de liberté : t₀,₉₇₅ = 2,57.
- **« d'un facteur qui peut atteindre 1,7 » est une borne qui n'existe pas.** Le 1,7 est observé dans une seule cellule, et l'intervalle à 95 % d'un écart type tiré de six graines va de 0,62 à 2,45 fois sa valeur. Phrase proposée : « dans la seule cellule contrôlée sur vingt-quatre graines, elles sont trop étroites d'un facteur 1,7 ; ailleurs, le facteur n'est pas mesuré. »
- **Intervalles de Welch** (`ca_bilan.out`, section 3) : (4, 1) [−0,069 ; −0,038] ; (4, 2) [−0,026 ; −0,008] ; (5, 1) [−0,069 ; −0,020] ; (5, 2) [−0,046 ; −0,025] ; (6, 1) [+0,084 ; +0,119] ; (6, 2) [−0,043 ; −0,013]. La clause S2 tient, et chaque effet est à 3,9 σ ou plus. Mais à (4, 1), l'intervalle déborde la borne −0,06 de la bande scellée : la cellule tient par sa valeur centrale seulement.

**9. Section 471 : « La pente −2,972 de l'ajustement gravé se retrouve sur les trois moyennes de μ = 2 ». C'est exact, mais ce n'est pas un rejeu.** C'est de l'arithmétique sur trois nombres publiés. Je retrouve à l'identique p = −2,9719, C = 24,280 et R² = 0,99714. L'ajustement libre de la règle du relevé redonne lui aussi A = 6,095, l'exposant 2,044 et le résidu 5,0·10⁻⁸ (`ca_bilan.out`, section 6). Hors carnet : ajuster trois paramètres sur trois points interpole les points. Le résidu de 5·10⁻⁸ du tome ne mesure donc rien. Phrase proposée : « La pente −2,972 se recalcule à l'identique à partir des trois moyennes du tome à μ = 2 (arithmétique, non un rejeu). »

**10. Section 473, point (a) : « Les trois points de μ = 2 n'avaient donc pas été audités en durée ». Non soutenu.** L'addendum à V344 (master, lignes 88727 et 88728) écrit que l'ajustement « doit être refait à durée contrôlée : sur les trois points convergés, il ne converge pas ». L'auteur avait donc trois points qu'il dit convergés, et ni le relevé ni le carnet n'en donnent la source. Le « donc » tire une absence de la seule séance lue, sans dire où d'autre on a cherché. Phrase proposée : « La séance, telle que je l'ai lue, ne contient d'audit de durée qu'à μ = 1, sur une graine. L'addendum à V344 parle pourtant d'un réajustement « sur les trois points convergés », dont je n'ai pas trouvé la source. Je ne sais pas si les points de μ = 2 ont été audités en durée. À 2 000 000 de pas, ils sont sous leur valeur longue de 0,017 ; 0,035 ; 0,028. »

**11. Section 472 : la clause S4 « tient » sans réserve.** Elle tient à la lettre, car le critère scellé de stabilité ne porte que sur n_c. Mais à L = 6, le tissu grossit encore de 1,8 % au doublement à μ = 1. L'échec 5 le dit ; la ligne de S4 ne le dit pas. Phrase proposée : « S4 tient à la lettre du scellé, dont le critère de stabilité ne porte que sur n_c. À L = 6, le tissu grossit encore de 1,8 % au doublement : 5,907 n'est pas une valeur stationnaire. » Même réserve pour « valeur longue » en section 473 : à L = 6, et à (L = 5, μ = 1) qui n'est pas stable, dire « valeur à 20 millions de pas ».

**12. Section 473 : « la valeur longue est 5,830 dans les deux programmes ».** Le programme de l'auteur n'avait qu'une graine. Sur cinq (la graine 1 et mes graines 101 à 104), à 24 M pas, il donne 5,835 ± 0,002 ; le pilote donne 5,830 ± 0,003 (scellé) et 5,827 ± 0,004 (mes graines) (`ca_mesures.out`). Proposer : « 5,83 dans les deux programmes (5,835 ± 0,002 sur cinq graines de l'auteur, contre-audit ; 5,830 ± 0,003 chez moi) ».

**13. La décomposition (`x46_ajout_demi_classe.py`, sections 472 et 473).**
- **« Exacte par construction » est vrai, mais vide.** L'écart est défini comme n_c − sommet.
- **Les conclusions sur le partage dépendent de la définition du sommet.** J'ai essayé trois définitions (`ca_bilan.out`, section 5).

| Définition du sommet | Écart sur les tours longs | Partage à (4, 1) : sommet / écart |
|---|---|---|
| A, parabole sur trois classes (celle du pilote) | 0,479 à 0,512 | −0,053 / −0,001 |
| B, la même parabole sur ln(créés) | 0,472 à 0,506 | voisin de A |
| C, moindres carrés sur cinq classes | 0,376 à 0,434 | −0,032 / −0,021 |

- **Ce qui ne dépend pas de la définition :** à 2 M pas, le sommet est plus bas dans les six cellules, et d'autant plus que L est grand à μ fixé ; l'écart s'ouvre de +0,21 à +0,24 à (6, 1).
- **« L'écart s'ouvre là où le tissu grossit encore » n'est pas une loi.** À une même part de 85 %, l'écart vaut +0,244 à (6, 1) et +0,016 à (5, 2) ; à 61 %, il vaut +0,070 à (6, 2).
- Phrase proposée en section 473 : « Avec le sommet pris par la parabole sur trois classes, l'écart vaut 0,479 à 0,512 sur les 72 tours longs. À 2 000 000 de pas, il va de 0,476 à 0,764 (moyenne 0,746 à (L = 6, μ = 1)). Avec une parabole des moindres carrés sur cinq classes, il vaut 0,38 à 0,43 sur les tours longs. « Une demi-classe » dépend donc de la définition du sommet. »

**14. Échec 4.**
- « Avant mesure je pensais qu'à L = 4 la durée ne comptait pas » : rien de tel n'est écrit dans le scellé, dont la bande [−0,06 ; +0,02] contient −0,054.
- « j'annonçais S1 en échec dans deux cellules » : le scellé écrit « J'attends un échec possible ».

Phrase proposée : « La bande scellée pour S2 venait des nombres du tome, pas d'une compréhension, et à (L = 4, μ = 1) l'effet mesuré touche presque son bord (−0,054 pour −0,06). J'attendais un échec possible de S1 dans deux cellules : elle tient dans les six. »

**15. Citations qui ne sont pas des sous-chaînes exactes de leur source.**
- Section 473, « Une demi-classe au-dessus du sommet du flux » : X-41 (ligne 83) écrit « une demi-classe au-dessus du sommet du flux », avec une minuscule.
- Échec 1, « à chercher » : le relevé du bain (ligne 49) écrit « à y chercher ».
- Échec 1, « où j'avais retrouvé son bain à 14 h 51 » : 14 h 51 est l'heure du mot de l'auteur, et le scellé de X-45 date de 14 h 56. Écrire « après son mot de 14 h 51 ».

**16. Section 471 : « Ma reconstruction se comporte, au tirage près, comme le programme de septembre ».** « Au tirage près » se lit « aux aléas du tirage près », soit le contraire d'un rejeu exact. Même formule dans le scellé, section 6. Écrire « tirage compris, au chiffre près ».

**17. Script `x46_rejeu_lecture.py` : il peut déclarer « R TIENT » à tort.** Les totaux de R1 et de R4 sont comptés sur les lignes trouvées, pas fixés à 7 et 11. J'ai retiré une ligne de la calcification, puis le bloc du clic à μ = 1 : le script répond « R1 6/6 … R TIENT » et « R4 8/8 … R TIENT » (`ca_test_lecture_tronquee.out`). Sur les sorties réelles, les totaux sont complets (7/7, 18/18, 4/4, 11/11) : le verdict tient, mais le script doit fixer ses totaux. Ses cibles sont bien celles du scellé (contrôlées une à une).

**18. Section 471 : « aucune disparition n'y est comptée ».** Ajouter : « par construction, le programme ne peut compter une disparition qu'en classe 3 (relevé, point 8) ; ce zéro n'est pas une mesure ». Le registre le dit déjà pour la règle du mouvement ; le rejeu montre que le compteur lui-même ne pourrait pas en voir.

**19. Section 472 : « Son programme, rejoué sur d'autres graines à 20 millions de pas : en cours ».** C'est fini : graines 2 à 7 → 5,93460 ; 5,89402 ; 5,91458 ; 5,92815 ; 5,90447 ; 5,88807. Avec la graine 1, la moyenne sur sept graines vaut 5,914 ± 0,007 (écart type 0,019), contre 5,912 ± 0,003 pour le pilote sur 24 graines. Écart −0,004 ± 0,008 contre mes six graines du pilote (`ca_mesures.out`). La valeur 5,93444 du tome V344 est une graine haute.

**20. Table de la section 472 : « −0,000 ».** Écrire « −0,0001 » (−0,00005).

## B. Le relevé contre les sources (`calc.cpp`, `cyc.cpp`, `cyc2.cpp`, `clic.cpp`)

Les douze conventions sont exactes dans ce qu'elles affirment. Je l'ai contrôlé pour : l'action ; d★ ; le tirage du type à 1/2 ; les trois refus du 2→3 et les cinq du 3→2 ; les deux facteurs de proposition ; l'acceptation logistique ; le Mersenne à 64 bits et l'ordre des tirages ; la fenêtre k > pas/5 ; l'exposition tous les 50 pas, prise avant le mouvement, pour les classes sous 40 ; les comptes à la valence d'avant le mouvement, l'arête créée et l'arête disparue restant hors compte ; le seuil 1000 à l'affichage et 2000 pour n_c ; l'interpolation dans le rapport ; le rapport nul sans construction ; le clic compté sans fenêtre ; la médiane de rang ⌊n/2⌋ ; la barre d'erreur égale à l'écart type à n − 1 divisé par √3 ; l'ajustement libre, qui se reproduit.

Omissions et inexactitudes, toutes mineures :
- (a) Point 4 : il manque le refus « triangle sans exactement deux apex », impossible sur une variété fermée.
- (b) Point 11 : il manque que q va de 3 à 19 et que n_c vaut −1 s'il n'y a pas d'inversion.
- (c) Point 10 : l'affichage s'arrête à la classe 13.
- (d) Point 7 : le rejeu exact dépend aussi des distributions uniformes de la bibliothèque standard du compilateur (libstdc++), pas du seul générateur.
- (e) Point 12 : les tétraèdres du germe portent la marque −1, ce qui équivaut à « n'en portent pas ».
- (f) « C'est cet audit que le tome V344 résume » : c'est l'addendum à V344 (master, ligne 88726), pas le tome.

Hors carnet, à signaler à l'auteur : à L = 5 et μ = 3, la liste du tome « 1,19 · 1,18 · 1,34 · 1,63 · 1,90 · 2,13 · 2,38 · 2,79 · 3,40 » saute la classe 12 (2,67 dans `x46_rejeu_hors_labo_A.out`). Elle n'est pas non plus croissante (1,19 puis 1,18), alors que le tome dit « croissant ». Une perte dans l'extraction du PDF n'est pas exclue, car la liste est coupée en fin de ligne avant 3,40.

## C. Ce que je confirme

- **Rejeu R, exact sur tout ce que j'ai relancé.** Mes compilations sont identiques octet pour octet à celles du pilote. J'ai relancé (`ca_rejeu.out`) :
  - 7 des 18 valeurs de R2 : (4,1) graines 1 et 2, (4,2) graine 3, (5,1) graine 1, (5,2) graine 2, (6,1) graine 3, (6,2) graine 1 ;
  - la calcification à μ = 3 : 4 expositions et 88 467 disparitions ;
  - le clic à μ = 3 : 152 999, 76 436, 76 563, 173 et 1 870 ;
  - une valeur de R3 : 5,83806.

  Le programme du pilote est reproductible (graine 4601 : 5,79180, comme dans `x46_table.out`). Ce rejeu prouve seulement que la reconstruction reproduit des nombres publiés dans le master. Il ne prouve rien de physique, et il ne prouve pas que la reconstruction soit le texte de la séance.
- **Chaque nombre des trois tables de n_c de la section 472** (moyennes, écarts types, erreurs, écarts au tome, effets et leurs ±), à l'exception du « 7,0 % ».
- **S1** 6/6, **S2** 6/6, **S3** et **S4** tiennent à la lettre du scellé ; **S5** tombe : de −0,0279 à −0,0061, moyenne −0,0130, 12 tours hors bande sur 72 (`ca_bilan.out`).
- **Échecs 3, 5 (sauf 7,0 %) et 6** : les nombres sont exacts. La position de l'auteur est à 3,05 écarts types sur six graines et à 1,47 sur vingt-quatre.
- **La « part du tissu »**, telle que la définit la puce, est bien calculée.
- **L'effet de la durée, sur mes propres graines et dans les deux programmes** (`ca_mesures.out`, partie B). À 2 M pas, n_c est trop bas à (L = 4, μ = 1) : −0,040 ± 0,008 dans le programme du pilote, −0,046 ± 0,008 dans celui de l'auteur (contre −0,054 ± 0,008 dans le carnet). Il est trop haut à (L = 6, μ = 1) : +0,085 ± 0,014 chez le pilote, +0,096 ± 0,013 chez l'auteur (carnet : +0,102 ± 0,009). Le sens et l'ordre de grandeur sont confirmés.
- **Les citations du master** (« PAROXYSME-6 : resserré, non retiré. », « 322 millions »), celles de X-41 (« introuvables », « depuis le début, ou presque », « régime stationnaire ») et les nombres du scellé repris dans le carnet.
- **Section 473, « Aucun état ne change »** : vrai, le registre n'est pas touché. Point (e) : aucun statut n'est changé en douce ; le défaut est l'inverse (point 2 ci-dessus).
- **Aucune occurrence de « le temps »** dans les sections auditées.

## D. Ce que je n'ai pas pu contrôler

- **La séance de septembre** : je ne peux pas lire si les sources reconstruits sont ceux de la séance. Cela vaut aussi pour les 18 valeurs par graine (le master ne donne que les moyennes), le premier lancement à 4 M pas sur L = 4 à 7, et l'heure de 18 h 25.
- **Les sections 474 et 475**, ainsi que « le noyau de X-45, sans le bain ».
- **L'origine des « trois points convergés »** de l'addendum à V344.
- **R1 à μ = 1, R2 à L = 5 et 6 pour les graines non relancées, R3 à L = 6 et R4 à μ = 2 et 1** : je les ai seulement lus dans les sorties du pilote, sans les relancer.
- **Les autres durées, et les cellules (5, 2) et (6, 2)** : faute de budget, je n'ai pas refait l'effet de la durée ailleurs qu'à (4, 1) et (6, 1).
