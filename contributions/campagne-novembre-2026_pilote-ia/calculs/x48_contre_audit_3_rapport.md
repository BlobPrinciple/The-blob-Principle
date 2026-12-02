# X-48 — contre-audit indépendant, troisième passage

Heure lue par `date` juste avant l'écriture : 2 décembre 2026, 20 h 06 min 59 s.
Fichiers : `calculs/x48_contre_audit/ca3_k6.py`, `ca3_citations_master.py` et leurs sorties. `ca3_k6.py` n'emploie que mon programme. Les citations du master sont relues par pdftotext.

## 1. Ce qui change une conclusion

1. **R2 : la correction de ton est allée trop loin, du côté favorable** (sections 498 et 503, RAPPORT, note E10).
   - La section 503 présente les nombres de R2 sans univers primordial comme « ce que la mesure demanderait à la conversion » : retour avant z ≈ 1,1, puis 21 à 38 % de la matière d'aujourd'hui créée depuis.
   - Or la même famille, ancrée sur l'univers primordial, place le changement de signe à z = 9,2 (S4) et de 13,6 à 15,7 (S5), et non à 1,1. Elle crée 3 à 11 % de la matière depuis, avec Ω_m de 0,31 à 0,34 au lieu de 0,38 à 0,49 (`ca3_k6.out`).
   - Le carnet disait cela au second passage ; ce n'est plus dit. L'époque et l'ampleur ne sont donc pas des « cibles lues dans la mesure » : elles dépendent de ce qu'on suppose de l'univers primordial.
   - Remplacer par : « Sans univers primordial, R2 place le changement de signe vers z ≈ 1,1 (21 à 38 % créés depuis, Ω_m de 0,38 à 0,49) ; ancrée, la même famille le place vers z ≈ 9 à 16 (3 à 11 %). Seuls les signes sont communs. »
   - La note E10 doit dire « sans univers primordial ».
2. **« Chacune des deux lectures du master porte une moitié du signal »** (section 498) gonfle le résultat.
   - V133 a le signe de l'époque z > 0,4. La loi du 12 juin a le signe d'aujourd'hui, mais K6 l'écarte à 9 σ et plus avec échange, et à 37 σ et plus sans échange.
   - Le master lui-même la jugeait « de sens opposé » à DESI.
   - Remplacer par : « V133 a le signe de la première époque ; la loi du 12 juin a celui de la seconde, mais elle est écartée (section 501). Aucune lecture du master ne rend les deux. »
3. **Note de la ligne E6 (VALIDATION) et VERROUILLAGE (« F-01 … à corriger »).** « La tension porte donc sur une prédiction qu'il ne tient plus pour active » efface une tension réelle.
   - Le master retire, le 8 juin, la valeur w(z = 2) = −1,001 parce que « w n'est pas dérivable de S » (deux proxys donnent −1,39 et ~0). Le texte du retrait ne cite pas DESI, et ce retrait ne résout aucun accord avec la mesure.
   - Le master garde w = −1 pour l'expansion pure (27 mai). Il ne retire pas P6 et P7, qui vont dans l'autre sens. Et il cite DR2 quatre jours plus tard.
   - Écrire : « Le master a retiré la valeur chiffrée de w (8 juin), parce qu'il ne sait pas la dériver ; l'écart de 2,8 à 4,2 σ entre DESI et w = −1 reste, mais n'est plus une prédiction revendiquée. Garder ou non F-01 : à l'auteur. »

## 2. Phrases trop fortes ou inexactes

1. **« Les trois lectures sont écartées de plus de cinq écarts-types »** (sections 489.6 et 501, RAPPORT, VERROUILLAGE). C'est vrai pour les deux premières. Pour la troisième, l'écart est de 5,0 σ avec les seuls baryons (+25,2 avec DES-SN5YR). Sans matière séparée, il n'est que de 1,5 à 6,3 de χ², soit 1,2 à 2,5 σ, et cette lecture revient à un ΛCDM de matière apparente 0,32. Écrire : « les deux premières lectures sont écartées de plus de 9 σ ; la troisième de 5,0 à 5,8 σ si la seule matière est baryonique, de 1,2 à 2,5 σ sans matière séparée ».
2. **Il existe une quatrième lecture, plus favorable, non dite : ρ_Λ = C + ν·3H²/(8πG)**, le « vide qui court ». Avec échange, c'est exactement R1m, avec ν = −ε/3 (algèbre refaite). La mesure sans univers primordial le préfère à 1,8 à 2,8 σ, avec ν = +0,036 à +0,052 : une énergie sombre qui décroît avec le temps, le signe même de la loi du 12 juin. À dire en section 501 : la loi pure (sans C) est écartée, sa version avec constante est R1m.
3. **Section 489.2, section 503, VALIDATION point 5 et RAPPORT : « Ma traduction en est une écriture » ; « X-48 a pris ce chantier ».** Il faut séparer ce qui vient de chacun :
   - *Du master* : arêtes pures = énergie sombre (§15.2) ; en expansion pure, ρ_Λ reste invariante (§16.2) ; la conversion d'arêtes pures en matière fait baisser la densité apparente (§16.1) ; le régime mixte est un chantier « à instrumenter pour comparaison DESI ». Le master parle d'un dénombrement d'arêtes, d'une conversion dans le sens tissu → matière (la création), et d'une instrumentation par le moteur.
   - *Du laboratoire (C-148c)* : c = 3H, c² = 24πG(ρ + V), V = c_inf²/(24πG).
   - *De toi* : la conservation de l'énergie entre ρ et V, le retour (Q > 0, tiré de V132 et non du 27 mai), la forme des lois, V ≥ 0.
   - Ta répartition de la section 492 est donc juste. « Une écriture » est défendable si l'on dit « une écriture possible, par l'ajustement, non l'instrumentation que le master annonce ». « X-48 est ce chantier » et « pris ce chantier » sont trop forts.
4. **Complément K6, section 4** : l'« exposant local d ln E / d ln(1+z) » qui passerait de 0,66 à 1,03 est en fait l'exposant moyen ln E / ln(1+z). L'exposant local vaut 0,89 et 1,41. L'erreur est sans effet sur les calculs.
5. **Le titre et le RAPPORT (« les signes changent avec l'époque »)** : à préciser, « sans univers primordial » (voir 1.1).

## 3. Points mineurs

- `x48_k6.py` n'est pas dans le commit 7fc37d1 : écrit à 19 h 53 min 52 s, sorties à 19 h 53 min 58 s. Le complément le précède bien. À dire, comme pour K5.
- Mon point mineur sur K5c (porte calculée à nuisances figées) n'est pas repris en section 497.
- Le RAPPORT cite `x48_contre_audit_3_rapport.md` avant son écriture. Il existe maintenant.

## 4. Ce que je confirme

- **Corrections du second passage** (A) : toutes appliquées, à la réserve du point mineur sur K5c. La règle est juste, le collage à la porte et les 2,2 σ sont rendus, le complément est donné comme posé après lecture, ainsi que l'attribution, le calendrier, S3, la parole de 17 h 27, Ω_m et le nom de fichier.
- **Citations nouvelles du master** : exactes (`ca3_citations_master.out`). La ligne « w(z) en régime mixte (dépendance redshift) » est un tableau sur deux lignes, et son statut « chantier (comparaison DESI) » est conforme.
- **Absences affirmées** : confirmées par recherche large.
  - « Régime mixte » n'a pas d'autre suite ; la seule autre occurrence, en CXXXI, porte sur un autre sujet.
  - P6 et P7 ne sont jamais retirées.
  - Aucune forme w_Blob(z) n'est dérivée.
  - Le P7 de §123.6 (repris en tête du master) est une autre pièce que la P7 de V133.
- **K6 refait par mon programme** : K6a (n = 1,0959 dans S1, +86,69), K6b (+1 409,91), K6c (sans matière, baryons, Ω_m = 0,30). Les cinq combinaisons concordent à 0,01 près.
- **Algèbre de K6** :
  - avec échange, E = (1+z)^{3(1−ν)/2}, qui est le bord A = 1 de R1m, avec ε = −3ν ;
  - sans échange, E = (1+z)^{3/2} ;
  - pour la lecture du master, w_eff = −1 + Ω_fond rend −0,68 et −0,073.
- **Dates** : le complément K6 est poussé à 19 h 52 min 26 s, avant le calcul. L'attente fausse (« plusieurs centaines ») est rendue sans complaisance.
- **K6d** : densités de w0waCDM, maxima vers z = 0,39 à 0,52 (1,04 avec Pantheon+), et pour R2 dans S2 : z = 1,06 à 1,12, 21,1 à 38,4 % créés, 5,5 à 12,7 % rendus. Tout est retrouvé.
- **Synthèses** : les nombres du RAPPORT, de VALIDATION, de VERROUILLAGE et du LISEZ-MOI sont conformes au carnet. Aucun état ne change. 46 carnets.

## 5. Non vérifié

- La version stochastique de Λ ~ 1/√N.
- Les valeurs publiées et la date de DR2.
- L'intention de l'auteur derrière « falsificateur gravé ».
