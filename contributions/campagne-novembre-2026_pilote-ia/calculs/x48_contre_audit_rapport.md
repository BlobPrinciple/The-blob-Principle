# X-48 — contre-audit indépendant, premier passage

Heure lue par `date` juste avant l'écriture : 2 décembre 2026, 18 h 19 min 40 s. Programmes et sorties : `calculs/x48_contre_audit/` (`ca_contre_calcul.py`, `ca_verifs.py`). Pièces lues : le scellé, l'écart déclaré, le calage, `x48_retour.py`, `x48_lecture.py`, les sorties des témoins, de T8, de S1 et de S2. S3 à S5 étaient en cours : pas jugés.

## 1. Fautes qui changent un nombre ou un verdict

Aucune trouvée. Tous les nombres que j'ai refaits par mon propre programme concordent (voir 4). Un point peut toutefois changer un classement, à la lettre :

- **S3, S4 et S5 ne sont pas classables par la lettre du scellé.** La section 6 dit, sans condition : un facteur de calage hors de 0,3 % entraîne que « S4 et S5 ne sont pas classées ». Or k_d = 0,97579 par la route écrite.
  - L'écart déclaré dit vrai : il est poussé à 17 h 55 min 54 s, et le premier cache de données est daté de 17 h 56 min 26 s ; il est donc antérieur à toute lecture des mesures. La route de remplacement n'a aucun paramètre libre.
  - Mais `x48_lecture.py` imprime TENUE ou FAUSSE pour E3, E4, E5, E6, E8 et E9, ainsi que pour la part S3 à S5 de E7, sans la mention promise au point 3 de l'écart (« route de remplacement, hors scellé sur ce point »). La mention doit être ajoutée à chacune de ces lignes, et la route EH doit être lue à côté.
  - Fait à dire aussi : T6 passe sur la route du scellé, avec un gain de −7,85, et w0, wa, Ω_m et H0 y restent dans la tolérance. Les deux garde-fous du scellé se contredisent donc ; par la lettre, c'est la porte du calage qui l'emporte.
  - L'écart vient de l'ajustement d'Eisenstein et Hu lui-même. J'en retrouve z_d = 1 020,70 au point de Planck, quand Planck donne 1 059,9. La porte de 0,3 % ne pouvait pas passer par cette route.

## 2. Phrases trop fortes ou inexactes

1. **Section 2, « à densité de matière à peu près constante »** : faux si la densité est rapportée au volume. `controle_moteur_vivant.out` donne 194 → 1 470 sommets, 0,4 → 0,3 tétraèdre par sommet et une étendue de 0,30 → 0,33 : le nombre de tétraèdres par unité de volume est multiplié par environ 4. Écrire : « à nombre de tétraèdres par sommet à peu près constant ; par volume, la matière s'y densifie ». La conclusion (le script ne dilue pas la matière) en sort renforcée.
2. **Section 5, Pantheon+ « sans les calibrateurs »** : la coupe z_HD > 0,01 garde 10 entrées marquées IS_CALIBRATOR, sur 1 590. Les retirer change peu : ε = −0,1096 au lieu de −0,1077, gain −3,48 au lieu de −3,37 (`ca_verifs.out`). Écrire : « z_HD > 0,01 (1 590 courbes, dont 10 de calibrateurs) ».
3. **C3, E7 et la section 10.** Mes notes attribuent aux pages 551 à 563 un autre critère : « DESI Y3 confirme w_a < −0,5 à plus de 5 σ », avec réfutation de V132 pour P6 et de V132–V133 pour P7. Le scellé en fait « un écart à Λ de plus de 5 σ », que E7 ne teste que sur les familles R. La phrase prévue (« le critère de 5 sigma que mes notes attribuent à V132–V133 n'est pas rempli ») demande un test sur w_a dans w0waCDM, que rien ne calcule.
4. **C1.** La pente « Λ croît avec le temps cosmique » est celle que mes notes attribuent à V133, comme lecture du signal de DESI Y1. Or w0 > −1 signifie que l'énergie sombre décroît aujourd'hui, ce qui correspond sous T-A à ε < 0. Le postulat de V132 (« stationnaire en moyenne ») admettrait aussi un bilan net nul. C1 est une lecture parmi d'autres : dire [H].
5. **T7** : le scellé demande une vérification jusqu'à z = 3 ; elle est faite jusqu'à 2,5, la grille s'arrêtant à 2,6.
6. **Non dit.**
   - À 18 h 13 min 40 s, après les sorties de S1, de S2, de S3 et d'une partie de S4 par la route EH, le programme a changé : grille ancrée de 9 001 à 2 401 points, Nelder–Mead de 4 à 3 relances, tolérances de 1e-6 à 1e-5 et de 1e-9 à 1e-8. Les témoins ont été refaits ensuite, et `x48_temoins.json` a été réécrit à 18 h 14.
   - J'ai comparé les deux versions sur S3, S4 par la route EH et les témoins : écarts de 1e-7 au plus. C'est sans effet, mais il faut le déclarer et dire quel fichier de témoins est versé.
   - Le programme versé au commit b17cec4 n'est pas celui qui a tourné : lecteurs de fichiers, grille et tolérances diffèrent.

## 3. Points mineurs

- **Dovekie** : le scellé ne donne pour ce jeu aucune valeur publiée de T5, ni de T4. Par la lettre (« si T1, T3 ou T5 échoue »), sa classabilité est indécidable ; E2 le compte parmi les quatre. E2 tient aussi sans lui.
- **T3 Union3** est jugé contre une valeur de mémoire, que le scellé dit lui-même indicative.
- **Neutrinos** : ω_ν,0 = 0,000659 par la formule de Komatsu, contre 0,06/93,14 = 0,000644. L'effet est négligeable.
- **« Magnitude marginalisée »** : c'est un profil, égal à la marginalisation à une constante près. Sans effet.
- **E9** est codé « au moins la moitié » quand le scellé dit « plus de la moitié ». Sans effet.
- **E7** est imprimé TENUE avant la fin de S4 et S5 : c'est prématuré.
- **Citations.** Celle de l'auteur de 17 h 27 n'existe dans aucun fichier du dépôt ; elle ne se contrôle pas. Les autres sont exactes dans leurs sources : 1er décembre, 22 h 25 ; carnet du 17 novembre, section 132.2, à 5 h 32 UTC ; « La famille n ne teste pas… » ; « Λ croît avec le temps cosmique » ; « Les temps pas le temps ! » ; la clause de ChatGPT dans FIL_5.

## 4. Ce que je confirme, et comment

- **Script de l'auteur.**
  - Ligne 167 : `n_mit = max(2, int(self.N * growth))`, avec growth = 0,12.
  - Ligne 169 : le parent est tiré uniformément.
  - Lignes 188 à 193 : retrait d'une arête d'un K4, aucun sommet n'est retiré. La suite des N est donc la même dans les trois bras.
  - Contrôle versé : N, étendue et tétraèdres par sommet sont conformes.
  - Notes V132–V133 : les quatre attributions sont conformes, à la nuance du point 2.3 près.
- **Formules.**
  - Forme fermée de R1m, retrouvée par dérivation.
  - Solution de R2 ; je retrouve ses minima par mon propre calcul, avec V intégré à part.
  - Signes : ε > 0 dilue la matière plus vite et fait croître V avec le temps.
  - T-A est un vide en interaction (w = −1) sur fond plat, avec H² = 8πG(ρ + V)/3.
  - Le seuil de 5 σ à deux paramètres vaut 28,74.
- **Contre-calcul** (`ca_contre_calcul.out` ; données brutes, sans les caches). Lambda, wCDM et R1m sur S1 et sur S2 avec les quatre jeux : tous les meilleurs ajustements, intervalles, χ² et gains concordent à moins de 1e-5. Par exemple :

  | combinaison | ε | un écart-type | χ² de Λ |
  |---|---|---|---|
  | S1 | −0,06354 | [−0,14781 ; +0,02134] | 10,2710 |
  | S2:union3 | −0,13674 | [−0,20424 ; −0,06840] | 38,8138 |
  | S2:desy5 | −0,15628 | gain −7,702 | — |

  Pour w0waCDM et R2, une grille puis un polissage retrouvent les minima de S1 et de S2:union3 à 1e-4. Aucun minimum n'est manqué ; un seul minimum sur chaque grille.
- **Programme.** Les caches sont identiques, à l'octet, aux lectures brutes. La covariance inverse de Dovekie est bien le triangle supérieur rangé par lignes : la lecture par le triangle inférieur donne 909 valeurs propres négatives. La distance est (1 + z_hel)·D_M(z_HD). Les unités du mode ancré, en Mpc et ω, sont justes. L'horizon sonore et la formule de r_d sont justes (147,01 Mpc).
- **Témoins**, selon les tolérances écrites :
  - T1 passe (0,29746 ; 10,271 ; h r_d = 101,54) ;
  - T2 passe ;
  - T3 passe pour les quatre jeux ;
  - T4 passe pour les trois jeux de référence ;
  - T5 passe (−4,65 ; −4,86 ; −10,03 ; −13,52) ;
  - T6 passe par les deux routes ;
  - T7 et T8 passent.
- **Verdicts de `x48_lecture.py`** : la logique de E1 à E9 suit le texte, à E9 près (voir 3). E1 est FAUSSE (demi-largeur 0,0846, sous 0,1) et E2 TENUE (de 1,84 à 2,78 σ, g de même signe) : je les retrouve.

## 5. Non vérifié

- Les valeurs publiées par DESI et par DES, et le texte de l'annexe A (pas de réseau).
- La parole de 17 h 27.
- Les ajustements en interaction « de mémoire » (E4).
- La convention de Cobaya pour Pantheon+ et DES-SN5YR.
- S3 à S5 et les familles R du mode ancré.
