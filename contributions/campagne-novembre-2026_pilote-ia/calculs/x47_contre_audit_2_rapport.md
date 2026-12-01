# X-47 — contre-audit indépendant, second passage : carnet, X47-PR4, nombres dérivés

1er décembre 2026, 21 h 10. Fichiers : `calculs/x47_contre_audit/ca2_*`. Les mentions « en cours » et « À COMPLÉTER » ne sont pas comptées.

## 1. Erreurs, les plus graves d'abord

1. **§ 482** : « Sur 3 253 naissances, aucune arête de naissance n'a quitté le tissu à q = 1. » `x47_pr4.c` ne mesure les arêtes absentes que chez les identités encore suivies et fidèles (`q_absent`, sous `if(m->fidele)`), soit 64. Remplacer par : « Chez les 64 identités encore suivies et fidèles à q = 1, aucune arête de naissance n'avait quitté le tissu ; les autres n'ont pas été examinées. » Faire la même précision dans la colonne du tableau.
2. **§ 478** : « Aucune égalité de recouvrement ne s'est jamais présentée ». Le § 477.12 et `x47_bilan2.out` (sans bain, L = 5 : « égalités : 1 ») disent le contraire. Remplacer par : « Aucune dans les essais de contrôle ; une seule en production. »
3. **§ 479** : « sur 1 120 000 relevés, 21 petits amas seulement s'en sont détachés ». Ces 21 sont des amas éligibles, comptés sur les chaînes entières ; les autres composantes ne sont pas comptées. Remplacer par : « sur les 1 120 000 relevés des chaînes entières, 21 amas éligibles seulement s'en sont détachés ».
4. **§ 482** : « de quelque façon qu'on le suive » ; deux façons seulement ont été essayées. Remplacer par : « suivi par ses arêtes ou par ses sommets ».
5. **§ 482** : « le bain local raccourcit la vie des amas ». La mesure tient (4 chaînes sur 4 ; Fisher, p = 0,006), mais au seuil 11 les deux bras ne sont pas à la même distance de la percolation (`x47_profil.out` : plus grande composante 0,56 contre 0,45). Remplacer par : « au seuil 11, les amas du bras local sont moins souvent encore suivis ».
6. **§ 481, titre** : « n'allonge pas la vie ». À L = 5, l'écart est de +0,013 et la clause des 0,01 est tenue. Remplacer par : « ne double pas la survie ». Plus loin, au lieu de « son effet change de signe », écrire : « l'écart cumulé change de signe, sans être net à aucune taille ».
7. **Ma lecture, § 481** : elle est rendue fidèlement, mais je l'avais écrite trop fort. Elle doit être marquée [H] : « pourrait dépendre de la distance à la percolation ».
8. **Des moyennes écrites comme des valeurs individuelles** : « chaque constituant touche 42 autres » (§ 484) et « une arête donnée change de valence tous les 1 326 pas » (§ 481) appellent « en moyenne ». « Finit sur le même état » (§ 478) devient « mêmes N3 et N1 finaux ».
9. **Titre et § 480** : « un sixième du volume ». Le bras local a 16 % de tétraèdres de plus que le bras mélangé, ce qui fait 13,9 % de son propre volume. Remplacer par : « un sixième de tétraèdres de plus ».
10. **Points mineurs.** § 477.8 : « sans aucune identité » doit devenir « sans décès ». § 482 : « 14 secondes » n'a aucune source versée. Scellé `668c302` : son contrôle et l'essai de la graine 61 précèdent de 36 s la dernière retouche du source ; le rejeu avec la version versée donne une sortie identique.

## 2. Ce que je confirme

- **Citations** : les 23 citations « » sont des sous-chaînes exactes du dépôt (`ca2_citations.out`) ; celles de ChatGPT ne se contrôlent que contre FIL_5. L'empreinte de X47-PR4 est identique.
- **Nombres** : les tableaux des § 479 à 483 sont retrouvés et bien arrondis. Les bilans versés sont identiques aux miens.
- **Lectures du point B** :
  - 16 % : tenu ;
  - « 0,15 à 0,17 » : tenu (0,147 à 0,174) ;
  - « presque plus de dépendance à la taille » : tenu comme description (0,226/0,250 ; 0,225/0,237 ; 0,133/0,132). L'horloge de X47-PR4 le recoupe : q = 1 en 1 304 et 1 402 pas, contre 1 326 et 1 400 estimés ;
  - 42 : tenu, en moyenne ;
  - aucune identité au-delà de q = 5 : tenu.
- **Point D** : la correction de ChatGPT est bien rendue aux § 477.10 et 482 ; seule la phrase de l'erreur 1 reste trop forte.
- **`x47_pr4.c`** : c'est `x47_upt.c` plus des ajouts, conforme au texte scellé.
  - Horloge : 9/N1 avant le mouvement, arête créée ou retirée exclue ; un même état est relevé plusieurs fois quand q franchit plusieurs multiples.
  - Fenêtres : cinq, à T/2 + j·T/10, avec remise à zéro.
  - Suivi : Jaccard des sommets, unique et mutuel.
  - Naissances et réussite : conformes.
- **Recomptes et rejeu** : les recomptes de `x47_pr4_bilan.out` sont justes. Les chaînes 47401 et 47402, rejouées, sont identiques champ par champ, et identiques aussi à `x47_upt.c`.
- **Heures** : le scellé est poussé à 20 h 58 min 12 s, la compilation a lieu à 20 h 58 min 19 s, la sortie est écrite à 20 h 58 min 33 s. Ce que le scellé dit avoir vu est complet à ma connaissance. Aucune heure n'est en avance sur un fichier, et le carnet n'emploie jamais « le temps ».
- **Mes cinq points** sont repris fidèlement, à la réserve du point 10.

## 3. Non contrôlé

- L = 6.
- « Premier nombre du laboratoire » ; « paroxysme » au sens du tome V343 ; ce que X-41 et X-42 disent.
- Les heures des pages de ChatGPT.
