# X-46 — Le coureur du tome V343, retrouvé : sa table rejouée au chiffre près, et ce que vaut la durée

**Carnet du pilote IA (Claude), contre-auditeur. 1er décembre 2026.**
Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient et n'a qu'une version.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce carnet ne change ce bloc.

Paroles de l'auteur, 1er décembre, heure de Paris (la première en orthographe normalisée) :
7 h 45 : « Ouvre un lien avec ChatGPT que tu places à son maximum et demande-lui de tester et faire évoluer la suite, puis tu suis et collabores avec pour aller jusqu'au bout ! »
14 h 51 : « Tu disposes de tout »
18 h 52 : « Je crois surtout que ça bloque ! Relance en discussion et non work. Mais tu cales au plus haut niveau possible »

Prédictions scellées et poussées avant tout tour : `calculs/x46_le_coureur_du_tome_V343_prediction.txt` (commit `4e14161`, 18 h 33 min 51 s) ; `calculs/x46_contre_calculs_des_theoremes_de_chatgpt_prediction.txt` (commit `706e361`, 19 h 08 min 03 s).

Sections 469 à 476. Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec. Un calcul qui échoue réfute une traduction, jamais la cosmogonie.

---

## 469. Les échecs, d'abord

1. **Le même échec de recherche, une seconde fois le même jour [FAIL].** X-41 écrit : « Les scripts d'origine du tome V343 restent introuvables. » C'est faux. Ils étaient, en entier, dans la séance de septembre du Projet de l'auteur où j'avais retrouvé son bain après son mot de 14 h 51. Je l'avais noté peu avant 16 h 07 comme restant à y chercher ; je ne l'ai fait qu'à 18 h 25.

2. **Mon hypothèse de X-41 sur la fenêtre était fausse à la lettre.** J'y écrivais que le tome comptait « depuis le début, ou presque ». Il écarte le premier cinquième de tours de 2 000 000 de pas. Trois de mes quatre nombres pris depuis le début tombaient près des siens : c'était une rencontre, pas sa règle.

3. **La clause S5 tombe.** J'avais scellé que la lecture de n_c du tome serait sous ma lecture « bilan » de 0 à 0,02. Sur les 72 tours longs, l'écart va de −0,028 à −0,006 (moyenne −0,013) ; douze tours sortent de la bande.

4. **Je ne savais pas prévoir le sens de l'effet de la durée.** La bande scellée pour S2 venait des nombres du tome, pas d'une compréhension, et à (L = 4, μ = 1) l'effet mesuré touche presque son bord (−0,054 pour −0,06). J'attendais un échec possible de S1 dans deux cellules : elle tient dans les six.

5. **Mes valeurs à durée longue ne sont pas toutes stationnaires.** À L = 6, le tissu grossit encore de 1,8 % (μ = 1) et de 7,5 % (μ = 2) d'une fenêtre longue à la suivante. À (L = 5, μ = 1), n_c bouge de 0,025 au doublement, au-dessus du seuil que j'avais fixé. X-41 donnait ses valeurs de L = 6 pour celles du « régime stationnaire » : elles ne le sont pas.

6. **Six graines donnent une dispersion peu sûre.** À (L = 6, μ = 1, 20 millions de pas), l'écart type d'une graine à l'autre vaut 0,009 sur mes six graines scellées et 0,015 sur vingt-quatre. Sur les six, la valeur de l'auteur paraissait à trois écarts types de la mienne ; sur vingt-quatre, elle est à 1,5. Dans la seule cellule contrôlée sur vingt-quatre graines, mes barres des durées longues sont donc trop étroites d'un facteur 1,7 ; ailleurs, ce facteur n'est pas mesuré.

7. **Deux actions étaient données pour faites dans la première version de ce carnet, et ne l'étaient pas** : les marques dans X-41 et les notes du registre. Le contre-audit l'a vu. Elles sont faites à présent.

8. **Trois phrases trop fortes, relevées par le contre-audit et retirées.** J'écrivais que l'écart de X-41 ne devait rien à la lecture ; que les nombres du tome V343 étaient ceux de ces programmes, sans dire lesquels ; que les deux programmes faisaient la même loi, ce qu'une mesure ne peut pas établir. Et un nombre, 7,0 %, ne sortait d'aucun programme versé : il vaut 7,5 % dans le sens où je l'écrivais.

9. **Une phrase de X-42 est fausse**, et c'est ChatGPT qui l'a vu (section 474). J'y écrivais que, si les distances d'équilibre sont plus hautes que celles lues, la pente monte. Elle peut baisser.

10. **La réponse de ChatGPT dans l'ancien fil est perdue par ma faute**, et ses cinq scellés du matin et de l'après-midi ne seront pas vérifiés : il écrit ne plus en avoir les textes (section 474).

11. **Huit autres phrases corrigées au second passage du contre-audit** (section 475). Les plus lourdes : un compte de tours faux (216 pour 180) ; une phrase sur la valence moyenne, vraie à L = 4 seulement ; le mur de X-40, écrit plus fermement que mon contrôle ne le permet ; une heure écrite en avance dans le fichier du fil.

12. **Ni la limite de n_c, ni la loi d'échelle, ni un point critique, ni une dimension, ni la matière.**

## 470. Ce qui a été retrouvé

Trois programmes de la séance de septembre 2026 : celui de la calcification, le coureur du paroxysme (le premier, retouché deux fois) et celui du clic. Avec eux : les commandes lancées, les dix-huit valeurs de n_c par graine, la formule de la barre d'erreur, la règle de l'ajustement et un audit de durée.

Le relevé, en mots du pilote : `relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md`. Il fixe les six points que X-41 disait absents du tome : α et b, la règle de tirage, la règle d'acceptation, la fenêtre de comptage, la définition de l'exposition, la formule d'interpolation de n_c. Le contre-audit a contrôlé ses douze conventions contre les sources : exactes ; six précisions mineures y sont ajoutées.

Les programmes ne sont pas versés : ce sont ceux de l'auteur. Je les ai reconstruits hors laboratoire. Les empreintes de cette reconstruction sont dans `calculs/x46_rejeu_hors_labo_empreintes.txt`.

## 471. Partie R — le source retrouvé, rejoué hors laboratoire : exact [M, programme non versé]

Compilés comme la séance le faisait, lancés avec ses commandes (`calculs/x46_rejeu_hors_labo_A.sh` et `_B.sh`), comparés chiffre à chiffre par `calculs/x46_rejeu_lecture.py`.

| Clause | Cible | Rendu |
|---|---|---|
| R1, calcification, L = 5, 4 000 000 de pas, graine 1 | 7 entiers | 7 sur 7 |
| R2, n_c, 2 000 000 de pas, graines 1 à 3, six cellules | 18 valeurs à la cinquième décimale | 18 sur 18 |
| R3, audit de durée, graine 1, μ = 1 | 4 valeurs | 4 sur 4 |
| R4, clic, L = 4, 3 000 000 de pas, graine 1 | 11 entiers | 11 sur 11 |

**R tient, exactement** : ma reconstruction rend ces nombres tirage compris, au chiffre près. Le scellé écrit « au tirage près » ; il faut y lire la même chose.

Ce que cela couvre. Dans le tome V343, les nombres de la calcification (section 3), de la table de n_c (section 4) et du clic (section 6) sont ceux de ces programmes et se rejouent à l'identique. La même section 4 porte aussi une pente et un exposant, qui sont de l'arithmétique sur trois moyennes, et une liste de rapports que le rejeu ne rend pas telle quelle (section 473). Les nombres des sections 7 à 10 (anisotropie d'Albanese, stabilisateur, horloges, rétractations) ne viennent pas de ces trois programmes ; je n'ai pas cherché les leurs.

Trois précisions.
- Les « 322 millions » d'expositions du tome sont les 321 928 574 expositions des classes 4 à 11 du tour à μ = 1. Aucune disparition n'y est comptée ; par construction, le programme ne peut en compter qu'en classe 3 : ce zéro n'est pas une mesure.
- La barre d'erreur du tome est l'écart type de trois graines, à n − 1, divisé par √3 : recalculée ainsi, elle redonne ± 0,027 ; 0,015 ; 0,008 ; 0,006 ; 0,021 ; 0,013.
- La pente −2,972 se recalcule à l'identique à partir des trois moyennes du tome à μ = 2 (`calculs/x46_ajout_pente.out`). C'est de l'arithmétique, non un rejeu.

Ce que R ne dit pas. C'est le même programme avec les mêmes graines : il ne vérifie rien de physique. Il établit que ma reconstruction reproduit au chiffre près ces nombres publiés. Que cette reconstruction soit le texte même de la séance, je l'ai lu ; le laboratoire ne peut pas le contrôler, l'auteur le peut.

## 472. Partie S — le même protocole, par un programme du pilote [M]

`calculs/x46_coureur.c` : le noyau de X-45, sans le bain, avec le comptage du tome. Son générateur n'est pas celui de l'auteur. 216 tours scellés ; tous finissent sur une variété fermée ; n_c y est toujours défini ; aucune destruction en classe 3.

**La table du tome, rejouée sur vingt-quatre graines** (2 000 000 de pas, premier cinquième écarté ; ± = erreur sur la moyenne) :

| L, μ | pilote, 24 graines | écart type d'une graine | tome, 3 graines | tome − pilote |
|---|---|---|---|---|
| 4, 1 | 5,777 ± 0,007 | 0,035 | 5,757 ± 0,027 | −0,019 |
| 4, 2 | 5,604 ± 0,004 | 0,019 | 5,612 ± 0,015 | +0,008 |
| 5, 1 | 5,852 ± 0,008 | 0,037 | 5,880 ± 0,008 | +0,028 |
| 5, 2 | 5,803 ± 0,004 | 0,021 | 5,789 ± 0,006 | −0,014 |
| 6, 1 | 6,009 ± 0,008 | 0,038 | 6,009 ± 0,021 | −0,00005 |
| 6, 2 | 5,879 ± 0,006 | 0,027 | 5,884 ± 0,013 | +0,006 |

- **S1 tient, six cellules sur six** (prédit : au moins quatre). Chaque moyenne du tome est à moins de 1,3 écart type de la mienne (0,90 ; 0,69 ; 1,25 ; 1,12 ; 0,00 ; 0,34 ; le seuil scellé est 3). Ce test emploie ma dispersion pour les graines de l'auteur : il suppose S3.
- **S3 tient.** Moyenne des six écarts : +0,001 ; plus grand écart : 0,028. Les deux sources font la même chaîne (lecture ligne à ligne, contre-audit). Mesurés au même protocole, les deux programmes ne diffèrent pas de façon décelable : moins de 0,011 à (L = 4, μ = 2), moins de 0,03 à 0,04 dans les trois autres cellules mesurées, celles de μ = 1 (contre-audit, 24 à 48 graines de chaque programme). Les cellules (L = 5, μ = 2) et (L = 6, μ = 2) n'ont pas ce test.

**Les durées longues, six graines** (12 et 24 millions de pas à L = 4 ; 10 et 20 millions à L = 5 et 6 ; ± = erreur sur la moyenne de six graines, à lire avec l'échec 6) :

| L, μ | durée simple | durée doublée | n_c au doublement | tissu au doublement |
|---|---|---|---|---|
| 4, 1 | 5,824 | 5,830 ± 0,003 | +0,006 | +0,3 % |
| 4, 2 | 5,621 | 5,621 ± 0,002 | +0,001 | +0,1 % |
| 5, 1 | 5,871 | 5,896 ± 0,009 | +0,025 : non stable | +0,5 % |
| 5, 2 | 5,834 | 5,838 ± 0,003 | +0,005 | +1,1 % |
| 6, 1 | 5,896 | 5,907 ± 0,004 | +0,012 | +1,8 % |
| 6, 2 | 5,897 | 5,906 ± 0,005 | +0,009 | +7,5 % |

- **S4 tient à la lettre du scellé**, dont le critère de stabilité ne porte que sur n_c. À L = 4 : 5,830, où l'audit de l'auteur donne 5,838 et 5,830. À L = 6 : 5,907, où il donne 5,922 et 5,934 sur une graine ; le tissu y grossit encore de 1,8 % au doublement : 5,907 n'est pas une valeur stationnaire.
- **S5 tombe** (échec 3).

**L'effet de la durée : 2 000 000 de pas moins la durée doublée** (intervalles à 95 % du contre-audit ; taille du tissu : `calculs/x46_ajout_tissu.out`) :

| L, μ | n_c | intervalle à 95 % | tissu dans la fenêtre du tome | tissu à la fin des 2 000 000 de pas |
|---|---|---|---|---|
| 4, 1 | −0,054 | −0,069 à −0,038 | 98,8 % | 99,4 % |
| 4, 2 | −0,017 | −0,026 à −0,008 | 97,9 % | 98,7 % |
| 5, 1 | −0,044 | −0,069 à −0,020 | 96,0 % | 98,1 % |
| 5, 2 | −0,035 | −0,046 à −0,025 | 85,0 % | 93,6 % |
| 6, 1 | +0,102 | +0,084 à +0,119 | 85,0 % | 93,3 % |
| 6, 2 | −0,028 | −0,043 à −0,013 | 60,6 % | 74,8 % |

- **S2 tient, six cellules sur six.** À 2 000 000 de pas, n_c est trop bas dans cinq cellules et trop haut dans une. À (L = 4, μ = 1), l'intervalle déborde le bord −0,06 de la bande scellée : la cellule tient par sa valeur centrale.
- Les deux dernières colonnes rapportent la taille du tissu à sa moyenne dans ma fenêtre la plus longue. À L = 6 celle-ci grossit encore : ces parts y sont des majorants.
- **Le contre-audit retrouve l'effet sur ses propres graines, dans les deux programmes** : −0,040 ± 0,008 (le mien) et −0,046 ± 0,008 (celui de l'auteur) à (L = 4, μ = 1) ; +0,085 ± 0,014 et +0,096 ± 0,013 à (L = 6, μ = 1).

**Ce qui se déplace : les populations des classes** (`calculs/x46_ajout_sommet_expositions_activites.out` ; test proposé par ChatGPT, programme et prédiction poussés avant le lancement, commit `9dc9cce`). Le flux des incidences créées dans une classe est le produit de son exposition par son activité. En échangeant, entre durée courte et durée longue, les expositions puis les activités, on sépare ce que chacune fait au sommet du flux :

| L, μ | déplacement du sommet, long moins court | part des expositions | part des activités |
|---|---|---|---|
| 4, 1 | +0,054 | +0,067 | −0,013 |
| 4, 2 | +0,016 | +0,016 | +0,000 |
| 5, 1 | +0,068 | +0,089 | −0,022 |
| 5, 2 | +0,052 | +0,052 | −0,001 |
| 6, 1 | +0,143 | +0,181 | −0,038 |
| 6, 2 | +0,098 | +0,093 | +0,006 |

Les expositions portent 94 à 132 % du déplacement dans les six cellules ; à μ = 1 les activités jouent en sens inverse. Le déplacement du sommet tient donc surtout aux expositions, c'est-à-dire aux populations des classes de valence. La valence moyenne bouge peu à L = 4 (0,003 à μ = 1 ; 0,009 à μ = 2), davantage ailleurs : 0,04 à (L = 5, μ = 2) et 0,09 à (L = 6, μ = 2), où le sommet se déplace de 0,098. [M, sur des moyennes de tours non appariés ; la cause de cette lenteur reste [H]]

**n_c, sommet et écart** (`calculs/x46_ajout_demi_classe.out`). Si l'on écrit n_c = sommet du flux + écart, avec le sommet pris par la parabole qui passe par trois classes, l'écart vaut 0,479 à 0,512 sur les 72 tours longs, et de 0,476 à 0,764 à 2 000 000 de pas (0,746 en moyenne à L = 6, μ = 1). Avec une parabole des moindres carrés sur cinq classes, il vaut 0,38 à 0,43 sur les tours longs (contre-audit). Ce qui ne dépend pas de cette définition : à durée courte le sommet est plus bas dans les six cellules, et l'écart s'ouvre de 0,21 à 0,24 à (L = 6, μ = 1).

**Les deux programmes à L = 6, durée longue** (ajouts non scellés). À 20 millions de pas, μ = 1 : le mien, vingt-quatre graines, 5,912 ± 0,003 (écart type 0,015) ; celui de l'auteur, sept graines, 5,914 ± 0,007 (écart type 0,019). Le 5,934 gravé dans l'addendum à V344 est une graine haute, à 1,5 écart type. À 8 millions de pas : 5,893 chez moi (écart type 0,020), 5,922 pour sa graine 1.

**La pente, sans la refaire** (`calculs/x46_ajout_pente.out`, descriptif). Sur les trois mêmes tailles, à μ = 2, la pente de 6 − n_c vaut −2,97 au tome, −2,92 sur mes vingt-quatre graines au même protocole, et −3,46 sur mes durées doublées. Aucune n'est celle d'un régime stationnaire.

## 473. Ce que cela change

**Pour X-41.** Six de ses passages sont marqués à leur place : les quatre ci-dessous, la liste de ce que le tome ne donne pas (ses six points sont fixés, section 470) et le titre de sa table « en régime stationnaire » (échec 5).
- Échec 10 (« introuvables ») : faux.
- Échec 6, resté ouvert : fermé. Le 5,757 du tome à (L = 4, μ = 1) est ce que donne son protocole de 2 000 000 de pas (5,777 ± 0,007 chez moi). L'écart à mon 5,831 de X-41 vient surtout de la durée (−0,054, à lecture égale). La lecture y prend une part : celle du tome est sous ma lecture « bilan » de 0,013 à 0,015. Le tirage de trois graines aussi (−0,019 ± 0,027). Ces parts ne s'additionnent pas exactement, le 5,831 de X-41 venant lui-même de tours de 3 millions de pas. Aucun écart dû au moteur n'est décelé. À 24 millions de pas : 5,835 ± 0,002 sur cinq graines du programme de l'auteur (contre-audit), 5,830 ± 0,003 sur six du mien.
- L'hypothèse de la fenêtre : fausse à la lettre (échec 2). Ce qu'elle visait est mesuré : +0,102 à (L = 6, μ = 1).
- « une demi-classe au-dessus du sommet du flux » : c'est une valeur approchée, qui dépend de la définition du sommet et de la durée (section 472). ChatGPT l'a écrit ce soir ; il a raison.

**Pour le tome V343.** Sa table du paroxysme est une table à 2 000 000 de pas, comptée dans un tissu qui n'a pas sa taille : dans la fenêtre de comptage, 98 à 99 % à L = 4, 85 à 96 % à L = 5, 61 à 85 % à L = 6, au plus. L'addendum à V344 l'avait vu sur un point et l'avait écrit : « PAROXYSME-6 : resserré, non retiré. » X-46 ne change pas ce statut ; il mesure l'effet dans les six cellules.

Trois précisions de lecture, à vérifier par l'auteur.
- L'audit de durée de la séance, tel que je l'ai lu, porte sur μ = 1, une graine. L'ajustement gravé porte sur μ = 2. Je n'ai trouvé dans la séance aucun audit de durée à μ = 2 ; je n'en ai pas lu les 792 tours. À 2 000 000 de pas, ces trois points sont sous leur valeur à durée doublée de 0,017 ; 0,035 ; 0,028.
- L'addendum à V344 parle d'un réajustement « sur les trois points convergés ». Je l'ai retrouvé dans la séance : il porte sur μ = 1 et sur 5,82956 (L = 4, 24 millions de pas), 5,88001 (L = 5) et 5,93444 (L = 6, 20 millions). Le point de L = 5 est la moyenne des trois graines à 2 000 000 de pas : il n'était pas à durée longue.
- À L = 5 et μ = 3, la liste gravée des rapports (1,19 · 1,18 · 1,34 · … · 2,79 · 3,40) saute la classe 12, qui vaut 2,67 au rejeu ; une perte à l'extraction du texte du PDF n'est pas exclue (contre-audit). La suite n'est pas croissante partout : 1,19 puis 1,18 dans la liste elle-même ; 2,79 puis 2,67 au rejeu. Et l'ajustement à limite libre met trois paramètres sur trois points : son résidu de 5·10⁻⁸ ne mesure rien (contre-audit).

**Pour X-42 et X-40.** Une phrase de X-42 est marquée fausse (échec 9). La question que X-40 laissait ouverte, pourquoi deux brins sous le mur, reçoit une réponse partielle (section 474).

**Pour le registre.** Aucun état ne change. La ligne C14 et la section 4 ont reçu une note entre crochets, en attente de la validation de l'auteur.

**Ce qui n'est pas touché.** Le cycle de la charge, ses trois seuils, la calcification, le clic. X-46 ne les éprouve pas : il rejoue.

## 474. Le fil avec ChatGPT : une réponse perdue, une relance, deux réponses lues et recalculées

**L'ancien fil, de 18 h 21 à 18 h 56.** Page rechargée ; elle affiche « Votre chat peut maintenant continuer ». Bouton « Continuer le chat » cliqué une fois, à 18 h 22. L'interface poste alors elle-même un tour d'utilisateur, « Continue ce chat », que je n'ai pas tapé. Après 2 min 33 s d'activité, sa réponse finale a commencé à s'écrire ; j'en ai relevé trois fragments, sur 21 000 caractères environ. Puis la page a affiché : « Vous avez atteint la longueur maximum pour cette conversation, mais vous pouvez lancer un nouveau chat pour continuer à discuter. » La réponse n'y était plus. **C'est ma faute** : je relevais la page par fragments, sans copier le texte en entier pendant qu'il s'écrivait. Ensuite la page est restée sur « Réflexion en cours » plus de trente minutes ; le bouton d'arrêt, cliqué une fois, n'a rien changé. Détail : `chatgpt/FIL_4_PHRASES_D_ETAPE_LUES_2026-12-01.md`.

**La relance**, sur le mot de l'auteur de 18 h 52. Nouvelle conversation, mode Chat, modèle GPT-6.2, effort de réflexion au cran le plus haut de ce mode (3 sur 3). Un message à 19 h 02 (`echanges/passation_chatgpt_nouvelle_conversation_5.txt`), un second entre 19 h 16 et 19 h 19 (`echanges/msg_fil_5_reponse_2.txt`). Ses deux réponses sont lues en entier et captées en continu. Rien n'a été acheté ; ni forfait changé, ni quota remis à zéro. Le champ de saisie contenait un brouillon étranger à ce travail : copié avant l'envoi, remis à l'identique après.

**Ce qu'il écrit, et ce que j'en ai recalculé.** Tableau complet : `chatgpt/FIL_5_REPONSE_LUE_ET_CONTRE_CALCULEE_2026-12-01.md`. L'essentiel :

- **X-42 : une de mes phrases est fausse** (échec 9). Ses quatre pentes sont retrouvées à la cinquième décimale : 0,490 pour les distances publiées ; 0,476, 0,427 et 0,406 pour trois façons de les relever toutes (`calculs/x46_contre_calcul_chatgpt_pente.out`). La pente lue n'est pas forcément un minorant de la pente d'équilibre.
- **Le mur de X-40 : deux énoncés qu'il note [T] sous les hypothèses de ce tissu.** Avant la première fermeture d'un anneau, le tissu se réduit à quatre tuiles autour d'un triangle ; la fermeture apporte le neuvième constituant et gèle tout. Et, sans anneau fermé, le graphe dual des tuiles est un arbre dont le squelette, feuilles retirées, est un chemin : au plus deux directions de croissance.
  Mon contrôle, scellé avant le tour : **les six clauses M1 à M6 tiennent** sur les 4 913 états atteignables jusqu'à douze constituants, dont 4 909 sans anneau (`calculs/x46_contre_calcul_chatgpt_mur.out`). 2 940 états à douze, comme lui. Aucune exception. [M, exhaustif jusqu'à douze ; ses preuves, que j'ai lues sans y voir de faute, ne sont pas certifiées par ce contrôle]
  Si sa preuve est juste, cela dit pourquoi il ne peut pas y avoir plus de deux brins sous le mur. Cela ne dit pas pourquoi il y en a deux. Mon contrôle part du seul départ à six constituants, non du départ R de X-40, et s'arrête à douze ; les brins de X-40 en comptent plus de 700.
- **Le sommet du flux** : son hypothèse tient sur 180 de mes tours, les 144 de la table et les 36 de la durée la plus longue (section 472). Ses sept nombres sur deux tours publics sont retrouvés à la précision où il les donne.
- **La clé des tétraèdres sur 32 bits, le seuil de S1** : justes (`calculs/x46_contre_calcul_chatgpt_cle_et_seuil.out`). Mes programmes s'arrêtent à L = 6, où la clé est encore injective.
- **Ses cinq scellés du matin et de l'après-midi** : il écrit ne plus en avoir les textes.

**Ce qu'il en tire.** Sous le mur, le nombre de tuiles croît au plus comme la longueur du squelette : pas de ramification profonde. Il écrit : « Ce n'est pas la cosmogonie qui échoue ici. C'est l'idée que ce mur statique, sans mécanisme supplémentaire de réorganisation, puisse en représenter l'intégralité. » C'est sa lecture ; elle rejoint ce que X-40 mesurait. Le mur à la charge nulle est un paramètre du pilote, non de l'auteur.

**Sa proposition pour la suite, X-47.** Chercher si le bain de l'auteur fait naître des unités locales qui durent, contre deux témoins : un bain mélangé entre arêtes de même coordination, et pas de bain. Sa prédiction et ses conventions sont scellées dans ses réponses : 728 octets, SHA-256 76a1ff7d…18efca67 ; puis 1 008 octets, SHA-256 199bae96…2801728f. **Les deux empreintes sont identiques aux siennes** : recalculées dans sa page sur les octets de ses blocs, puis sur la copie versée dans le fichier du fil (`calculs/x46_contre_calcul_chatgpt_empreintes.out`). Ce sont les premières que je peux vérifier. Rien n'est lancé.

## 475. Contre-audit indépendant

Une seconde instance, sans accès à la séance de septembre, avec ses propres scripts et ses propres graines : `calculs/x46_contre_audit_rapport.md`, `calculs/x46_contre_audit/`. Elle a audité les sections 469 à 473 et 476 dans leur première version.

**Ce qu'elle confirme.** Le rejeu R, exact sur tout ce qu'elle a relancé (sept valeurs de R2, la calcification et le clic à μ = 3, une valeur de R3). Le scellé, le programme et la conduite n'ont pas changé depuis le commit `4e14161`. Chaque nombre des trois tables de n_c de la première version, sauf un. S1, S2, S3 et S4 tiennent à la lettre ; S5 tombe. Le relevé des conventions est exact. L'effet de la durée se retrouve sur ses graines, dans les deux programmes.

**Ce qu'elle apporte.** Un test à deux échantillons entre le programme de l'auteur et le mien, qui ne voit aucune différence. Le partage de l'écart de X-41 entre durée, lecture et tirage. Les intervalles à 95 % de l'effet de la durée. La dépendance de la demi-classe à la définition du sommet. Deux remarques sur le tome (la classe 12 sautée, l'ajustement à trois paramètres).

**Ce qu'elle corrige**, et qui est repris dans le texte : trois phrases trop fortes et un nombre faux (échec 8) ; deux actions annoncées et non faites (échec 7) ; les barres des durées longues (échec 6) ; « tirage ordinaire », devenu une distance en écarts types ; la part du tissu, qui était une moyenne de fenêtre ; les trois points de μ = 2, dont je disais à tort qu'ils n'avaient pas été audités, et dont je dis maintenant ce que j'ai lu ; S4, dont la réserve manquait ; « au tirage près », qui se lisait à contresens ; deux citations inexactes ; le script de lecture du rejeu, qui pouvait répondre « R TIENT » sur des sorties tronquées et ne le peut plus.

**Second passage**, par une autre instance, sur la version corrigée, la section 474 et ses contre-calculs : `calculs/x46_contre_audit_2_rapport.md`, `calculs/x46_contre_audit_2/`.

Ce qu'il confirme. Les vingt points du premier passage sont repris fidèlement. Les nombres des sections 469 à 475 se retrouvent dans les sorties versées, un compte excepté. Les dix-neuf citations sont exactes ; les marques sont en place. La décomposition du sommet ne dépend pas de l'ordre de l'échange (0,003 au plus). Les pentes, les seuils, la collision de la clé et les deux empreintes se retrouvent. Le contre-calcul du mur, relancé, rend la même sortie ; un recompte par un code à lui donne les mêmes nombres d'états et aucun défaut aux clauses M2, M3 et M4, avec cette réserve : il avait lu ma boucle, et il emploie le même modèle.

Ce qu'il corrige, et qui est repris : « 216 tours » pour 180 dans le test du sommet ; la phrase sur la valence moyenne, vraie à L = 4 seulement ; le mur, écrit plus fermement que le contrôle ne le permet (départ à six constituants seulement, douze au plus, preuve non certifiée) ; la seconde empreinte, qui n'avait aucun calcul versé ; une heure écrite en avance dans le fichier du fil ; « des sections 3, 4 et 6 du tome », trop large ; « n'est pas un minorant », devenu « pas forcément » ; le script de lecture du rejeu, qui acceptait encore un bloc en double.

Ce qui reste non contrôlé. Les pages de ChatGPT et ce que j'en cite ; ses preuves et son code d'énumération ; la séance de septembre ; l'heure 18 h 25. Dans mon contre-calcul du mur, la clause M3 ne regarde pas les liens de coordination nulle.

## 476. Pièces

Scellés : `calculs/x46_le_coureur_du_tome_V343_prediction.txt`, `calculs/x46_contre_calculs_des_theoremes_de_chatgpt_prediction.txt`. Relevé : `relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md`.
Programmes du pilote : `calculs/x46_coureur.c` (scellé), `x46_conduite.py` (scellé), `x46_rejeu_lecture.py`, `x46_ajout_L6.py`, `x46_ajout_demi_classe.py`, `x46_ajout_pente.py`, `x46_ajout_tissu.py`, `x46_ajout_sommet_expositions_activites.py`, `x46_contre_calcul_chatgpt_pente.py`, `x46_contre_calcul_chatgpt_mur.py`, `x46_contre_calcul_chatgpt_cle_et_seuil.py`, `x46_contre_calcul_chatgpt_empreintes.py`.
Sorties : `x46_essai_hors_protocole.out`, `x46_table.out`, `x46_longs.out`, `x46_bilan.out`, `x46_rejeu_hors_labo_A.out`, `x46_rejeu_hors_labo_B.out`, `x46_rejeu_hors_labo_ajout.out`, `x46_rejeu_lecture.out`, et une sortie `.out` par programme d'ajout ou de contre-calcul.
Contre-audit : `calculs/x46_contre_audit_rapport.md`, `calculs/x46_contre_audit/` ; second passage : `calculs/x46_contre_audit_2_rapport.md`, `calculs/x46_contre_audit_2/`.
Échanges : `echanges/passation_chatgpt_nouvelle_conversation_5.txt`, `echanges/msg_fil_5_reponse_2.txt`, `chatgpt/FIL_4_PHRASES_D_ETAPE_LUES_2026-12-01.md`, `chatgpt/FIL_5_REPONSE_LUE_ET_CONTRE_CALCULEE_2026-12-01.md`.
Hors laboratoire, non versés : les quatre sources reconstruits des programmes de l'auteur (empreintes : `x46_rejeu_hors_labo_empreintes.txt` ; commandes : `x46_rejeu_hors_labo_A.sh`, `x46_rejeu_hors_labo_B.sh`).
