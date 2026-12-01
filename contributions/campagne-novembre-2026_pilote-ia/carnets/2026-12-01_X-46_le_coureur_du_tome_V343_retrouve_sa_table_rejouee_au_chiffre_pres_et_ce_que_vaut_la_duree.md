# X-46 — Le coureur du tome V343, retrouvé : sa table rejouée au chiffre près, et ce que vaut la durée

**Carnet du pilote IA (Claude), contre-auditeur. 1er décembre 2026.**
Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient et n'a qu'une version.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce carnet ne change ce bloc.

Paroles de l'auteur, 1er décembre, heure de Paris (la première en orthographe normalisée) :
7 h 45 : « Ouvre un lien avec ChatGPT que tu places à son maximum et demande-lui de tester et faire évoluer la suite, puis tu suis et collabores avec pour aller jusqu'au bout ! »
14 h 51 : « Tu disposes de tout »

Prédiction scellée et poussée avant tout tour : `calculs/x46_le_coureur_du_tome_V343_prediction.txt`, commit `4e14161`, 18 h 33 min 51 s.

Sections 469 à 476. Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec. Un calcul qui échoue réfute une traduction, jamais la cosmogonie.

---

## 469. Les échecs, d'abord

1. **Le même échec de recherche, une seconde fois le même jour [FAIL].** X-41 écrit : « Les scripts d'origine du tome V343 restent introuvables. » C'est faux. Ils étaient, en entier, dans la séance de septembre du Projet de l'auteur où j'avais retrouvé son bain à 14 h 51. Je l'avais noté à 16 h 07 comme « à chercher » ; je ne l'ai fait qu'à 18 h 25.

2. **Mon hypothèse de X-41 sur la fenêtre était fausse à la lettre.** J'y écrivais que le tome comptait « depuis le début, ou presque ». Il écarte le premier cinquième de tours de 2 000 000 de pas. Trois de mes quatre nombres « depuis le début » tombaient près des siens : c'était une rencontre, pas sa règle.

3. **La clause S5 tombe.** J'avais scellé que la lecture de n_c du tome serait sous ma lecture « bilan » de 0 à 0,02. Sur les 72 tours longs, l'écart va de −0,028 à −0,006 (moyenne −0,013).

4. **Je ne savais pas prévoir le sens de l'effet de la durée.** Avant mesure je pensais qu'à L = 4 la durée ne comptait pas. Elle compte : −0,054 ± 0,008. La bande scellée pour S2 venait des nombres du tome, pas d'une compréhension. Et j'annonçais S1 en échec dans deux cellules : elle tient dans les six.

5. **Mes valeurs longues ne sont pas toutes stationnaires.** À L = 6, le tissu grossit encore de 1,8 % (μ = 1) et de 7,0 % (μ = 2) entre mes fenêtres de 10 et de 20 millions de pas. À (L = 5, μ = 1), n_c bouge de 0,025 au doublement, au-dessus du seuil que j'avais fixé. X-41 donnait ses valeurs de L = 6 pour celles du « régime stationnaire » : elles ne le sont pas.

6. **Six graines sous-estiment la dispersion.** À (L = 6, μ = 1, 20 millions de pas), l'écart type d'une graine à l'autre vaut 0,009 sur mes six graines scellées et 0,015 sur vingt-quatre. Sur les six, la valeur de l'auteur paraissait à trois écarts types de la mienne ; sur vingt-quatre, elle est à 1,5. Mes barres des durées longues, section 472, sont donc trop étroites, d'un facteur qui peut atteindre 1,7.

7. **Je décris l'effet de la durée, je ne l'explique pas.** La décomposition de la section 472 est exacte par construction ; pourquoi le sommet du flux se déplace n'est pas établi.

8. **La réponse de ChatGPT est perdue** (section 474).

9. **Ni la limite de n_c, ni la loi d'échelle, ni un point critique, ni une dimension, ni la matière.**

## 470. Ce qui a été retrouvé

Trois programmes de la séance de septembre 2026 : celui de la calcification, le coureur du paroxysme (le premier, retouché deux fois) et celui du clic. Avec eux : les commandes lancées, les dix-huit valeurs de n_c par graine, la formule de la barre d'erreur, la règle de l'ajustement et un audit de durée.

Le relevé, en mots du pilote : `relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md`. Il fixe les six points que X-41 disait absents du tome : α et b, la règle de tirage, la règle d'acceptation, la fenêtre de comptage, la définition de l'exposition, la formule d'interpolation de n_c.

Les programmes ne sont pas versés : ce sont ceux de l'auteur. Je les ai reconstruits hors laboratoire. Les empreintes de cette reconstruction sont dans `calculs/x46_rejeu_hors_labo_empreintes.txt`.

## 471. Partie R — le source retrouvé, rejoué hors laboratoire : exact [M, programme non versé]

Compilés comme la séance le faisait, lancés avec ses commandes (`calculs/x46_rejeu_hors_labo_A.sh` et `_B.sh`), comparés chiffre à chiffre par `calculs/x46_rejeu_lecture.py`.

| Clause | Cible | Rendu |
|---|---|---|
| R1, calcification, L = 5, 4 000 000 de pas, graine 1 | 7 entiers | 7 sur 7 |
| R2, n_c, 2 000 000 de pas, graines 1 à 3, six cellules | 18 valeurs à la cinquième décimale | 18 sur 18 |
| R3, audit de durée, graine 1, μ = 1 | 4 valeurs | 4 sur 4 |
| R4, clic, L = 4, 3 000 000 de pas, graine 1 | 11 entiers | 11 sur 11 |

**R tient, exactement.** Ma reconstruction se comporte, au tirage près, comme le programme de septembre. Les nombres du tome V343 sont ceux de ces programmes, et ils se rejouent à l'identique.

Trois précisions que ce rejeu donne.
- Les « 322 millions » d'expositions du tome sont les 321 928 574 expositions des classes 4 à 11 du tour à μ = 1 ; aucune disparition n'y est comptée, ni dans les 27 576 207 du tour à μ = 3.
- La barre d'erreur du tome est l'écart type de trois graines, à n − 1, divisé par √3 : recalculée ainsi, elle redonne ± 0,027 ; 0,015 ; 0,008 ; 0,006 ; 0,021 ; 0,013.
- La pente −2,972 de l'ajustement gravé se retrouve sur les trois moyennes de μ = 2 (`calculs/x46_ajout_pente.out`).

Ce que R ne dit pas. C'est le même programme avec les mêmes graines : il ne vérifie rien de physique. Il établit que le relevé décrit bien ce qui a produit le tome.

## 472. Partie S — le même protocole, par un programme du pilote [M]

`calculs/x46_coureur.c` : le noyau de X-45, sans le bain, avec le comptage du tome. Son générateur n'est pas celui de l'auteur. 216 tours scellés ; tous finissent sur une variété fermée ; n_c y est toujours défini ; aucune destruction en classe 3.

**La table du tome, rejouée sur vingt-quatre graines** (2 000 000 de pas, premier cinquième écarté ; ± = erreur sur la moyenne) :

| L, μ | pilote, 24 graines | écart type d'une graine | tome, 3 graines | tome − pilote |
|---|---|---|---|---|
| 4, 1 | 5,777 ± 0,007 | 0,035 | 5,757 ± 0,027 | −0,019 |
| 4, 2 | 5,604 ± 0,004 | 0,019 | 5,612 ± 0,015 | +0,008 |
| 5, 1 | 5,852 ± 0,008 | 0,037 | 5,880 ± 0,008 | +0,028 |
| 5, 2 | 5,803 ± 0,004 | 0,021 | 5,789 ± 0,006 | −0,014 |
| 6, 1 | 6,009 ± 0,008 | 0,038 | 6,009 ± 0,021 | −0,000 |
| 6, 2 | 5,879 ± 0,006 | 0,027 | 5,884 ± 0,013 | +0,006 |

- **S1 tient, six cellules sur six** (prédit : au moins quatre). Chaque moyenne du tome est un tirage ordinaire de son protocole.
- **S3 tient.** Moyenne des six écarts : +0,001 ; plus grand écart : 0,028. Au même protocole, les deux programmes font la même loi.

**Les durées longues, six graines** (12 et 24 millions de pas à L = 4 ; 10 et 20 millions à L = 5 et 6) :

| L, μ | durée courte | durée longue | n_c au doublement | tissu au doublement |
|---|---|---|---|---|
| 4, 1 | 5,824 | 5,830 ± 0,003 | +0,006 | +0,3 % |
| 4, 2 | 5,621 | 5,621 ± 0,002 | +0,001 | +0,1 % |
| 5, 1 | 5,871 | 5,896 ± 0,009 | +0,025 : non stable | +0,5 % |
| 5, 2 | 5,834 | 5,838 ± 0,003 | +0,005 | +1,1 % |
| 6, 1 | 5,896 | 5,907 ± 0,004 | +0,012 | +1,8 % |
| 6, 2 | 5,897 | 5,906 ± 0,005 | +0,009 | +7,0 % |

- **S4 tient.** À μ = 1 : 5,830 à L = 4, où l'audit de l'auteur donne 5,838 et 5,830 ; 5,907 à L = 6, où il donne 5,922 et 5,934 sur une graine.
- **S5 tombe** (échec 3).

**L'effet de la durée : 2 000 000 de pas moins la durée longue.**

| L, μ | n_c | part du tissu atteinte à 2 000 000 de pas |
|---|---|---|
| 4, 1 | −0,054 ± 0,008 | 98,8 % |
| 4, 2 | −0,017 ± 0,004 | 97,9 % |
| 5, 1 | −0,044 ± 0,011 (durée longue non stable) | 96,0 % |
| 5, 2 | −0,035 ± 0,005 | 85,0 % |
| 6, 1 | +0,102 ± 0,009 | 85,0 % |
| 6, 2 | −0,028 ± 0,007 | 60,6 % |

- **S2 tient, six cellules sur six.** À 2 000 000 de pas, n_c est trop bas dans cinq cellules et trop haut dans une.
- La « part du tissu » est le nombre moyen de tétraèdres dans la fenêtre du tome, rapporté à celui de ma fenêtre la plus longue. À L = 6 celle-ci grossit encore : ces parts y sont surestimées.

**Une décomposition, exacte par construction** (`calculs/x46_ajout_demi_classe.py`, ajout non scellé, sans nouveau tour). n_c = sommet du flux des incidences créées + écart. Différences entre 2 000 000 de pas et la durée longue :

| L, μ | n_c | sommet | écart |
|---|---|---|---|
| 4, 1 | −0,054 | −0,053 | −0,001 |
| 4, 2 | −0,017 | −0,017 | −0,001 |
| 5, 1 | −0,044 | −0,067 | +0,023 |
| 5, 2 | −0,035 | −0,052 | +0,016 |
| 6, 1 | +0,102 | −0,142 | +0,244 |
| 6, 2 | −0,028 | −0,098 | +0,070 |

À durée courte, le sommet est plus bas dans les six cellules, d'autant plus que la taille est grande. L'écart s'ouvre là où le tissu grossit encore. Le signe de l'effet dit lequel des deux l'emporte. Pourquoi le sommet se déplace de 0,05 à L = 4, où la valence moyenne ne bouge que de 0,003 : non établi. [OPEN]

**Les deux programmes à L = 6, durée longue** (ajouts non scellés). Mon programme, vingt-quatre graines, μ = 1 : 5,893 (écart type 0,020) à 8 millions de pas et 5,912 (écart type 0,015) à 20 millions. Les deux valeurs de l'audit de l'auteur, 5,922 et 5,934, sont à 1,5 écart type au-dessus. Son programme, rejoué sur d'autres graines à 20 millions de pas : en cours à l'heure de ce versement.

**La pente, sans la refaire** (`calculs/x46_ajout_pente.out`, descriptif). Sur les trois mêmes tailles, à μ = 2, la pente de 6 − n_c vaut −2,97 au tome, −2,92 sur mes vingt-quatre graines au même protocole, et −3,46 sur mes durées longues. Aucune n'est celle d'un régime stationnaire.

## 473. Ce que cela change

**Pour X-41.** Quatre de ses phrases sont marquées à leur place.
- Échec 10 (« introuvables ») : faux.
- Échec 6, resté ouvert : fermé. Le 5,757 du tome à (L = 4, μ = 1) est ce que donne son protocole de 2 000 000 de pas (5,777 ± 0,007 chez moi) ; la valeur longue est 5,830 dans les deux programmes. Ni la lecture, ni le moteur : la durée.
- L'hypothèse de la fenêtre : fausse à la lettre (échec 2). Ce qu'elle visait est mesuré : +0,102 ± 0,009 à (L = 6, μ = 1).
- « Une demi-classe au-dessus du sommet du flux » : c'est une valeur approchée. L'écart vaut 0,48 à 0,51 sur les tours longs et monte à 0,75 à 2 000 000 de pas quand le tissu grossit. ChatGPT l'a écrit ce soir ; il a raison.

**Pour le tome V343.** Sa table du paroxysme est une table à 2 000 000 de pas, prise dans un tissu qui n'a pas atteint sa taille : 98 à 99 % à L = 4, 85 à 96 % à L = 5, 61 à 85 % à L = 6. L'addendum à V344 l'avait vu sur un point et l'avait écrit : « PAROXYSME-6 : resserré, non retiré. » X-46 ne change pas ce statut ; il mesure l'effet dans les six cellules.

Une précision de lecture. L'audit de durée de la séance porte sur μ = 1, une graine. L'ajustement gravé porte sur μ = 2. Les trois points de μ = 2 n'avaient donc pas été audités en durée : à 2 000 000 de pas ils sont sous leur valeur longue de 0,017 ; 0,035 ; 0,028.

**Pour le registre.** Aucun état ne change. La ligne C14 et la section 4 reçoivent une note entre crochets, en attente de la validation de l'auteur.

**Ce qui n'est pas touché.** Le cycle de la charge, ses trois seuils, la calcification, le clic. X-46 ne les éprouve pas : il rejoue.

## 474. Le fil avec ChatGPT, de 18 h 22 à 19 h

**18 h 21.** Page rechargée. Elle affiche « Votre chat peut maintenant continuer ». Bouton « Continuer le chat » cliqué une fois, à 18 h 22. L'interface poste alors elle-même un tour d'utilisateur, « Continue ce chat » : troisième tour du fil, que je n'ai pas tapé.

**Ce que j'ai lu.** Une phrase d'étape : l'erratum X-43 est public, il l'intègre à son verdict sur X-41. Puis, après 2 min 33 s d'activité, sa réponse finale a commencé à s'écrire. J'en ai relevé trois fragments à l'écran, sur 21 000 caractères environ :
- trois désaccords annoncés : l'écart d'une demi-classe de X-41 n'est pas une identité de l'estimateur ; dans X-42, relever les quatre distances d'équilibre peut abaisser leur pente ; et, noté [T] sous les hypothèses du tissu de X-40, un anneau sous le mur impose le gel à neuf à toute taille ;
- ses pièces du matin : PR1, 8 h 03 min 45 s, 10 978 octets, SHA-256 d7e198a2fdaaa9ed5516db662f32b15969bf98fc29a451975524bff66c1e3a00 ; PR2, 8 h 12 min 36 s, 2 246 octets, SHA-256 058889837557a9de9fe9a8efce1c7003eff3928ab52d9b33a511b99732386ff5, avec le début de son texte ;
- le mur : 1, 8, 56, 204, 552, 1 152 états de six à onze constituants, 1 973 états, 4 076 transitions, huit transitions fermantes vers quatre états gelés à neuf.

**Ce qui est perdu, et par ma faute.** La page a ensuite affiché : « Vous avez atteint la longueur maximum pour cette conversation, mais vous pouvez lancer un nouveau chat pour continuer à discuter. » La réponse n'y était plus. Je relevais la page par fragments ; je n'avais pas copié le texte en entier pendant qu'il s'écrivait.

**Ce que je peux contrôler de ces fragments.**
- La demi-classe : il a raison (section 473).
- Le mur : ses six comptes par taille, ses totaux, ses huit transitions fermantes et ses quatre états gelés à neuf sont ceux de `calculs/x41_ajout_gel_a_neuf.out`. Ce fichier est public : l'accord ne prouve pas que son énumération est indépendante.
- Ses empreintes : non recalculables, les textes étant incomplets. Ses deux autres désaccords : arguments non lus.

**Ensuite.** Après rechargement la page affiche « Réflexion en cours », sans texte, pendant plus de trente minutes. À 18 h 52 l'auteur écrit : « Je crois surtout que ça bloque ! Relance en discussion et non work. Mais tu cales au plus haut niveau possible ». Bouton d'arrêt cliqué une fois à 18 h 56, sans effet visible. La relance se fait dans une nouvelle conversation, en mode « Chat » : `echanges/passation_chatgpt_nouvelle_conversation_5.txt`.

Rien n'a été acheté ; ni forfait changé, ni quota remis à zéro.

## 475. Contre-audit indépendant

Non fait à l'heure de ce versement : ce carnet est versé avant contre-audit.

## 476. Pièces

Scellé : `calculs/x46_le_coureur_du_tome_V343_prediction.txt`. Relevé : `relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md`.
Programmes du pilote : `calculs/x46_coureur.c` (scellé), `x46_conduite.py` (scellé), `x46_rejeu_lecture.py`, `x46_ajout_L6.py`, `x46_ajout_demi_classe.py`, `x46_ajout_pente.py`.
Sorties : `x46_essai_hors_protocole.out`, `x46_table.out`, `x46_longs.out`, `x46_bilan.out`, `x46_rejeu_hors_labo_A.out`, `x46_rejeu_hors_labo_B.out`, `x46_rejeu_lecture.out`, `x46_ajout_L6.out`, `x46_ajout_demi_classe.out`, `x46_ajout_pente.out`.
Hors laboratoire, non versés : les quatre sources reconstruits des programmes de l'auteur (empreintes : `x46_rejeu_hors_labo_empreintes.txt` ; commandes : `x46_rejeu_hors_labo_A.sh`, `x46_rejeu_hors_labo_B.sh`).
