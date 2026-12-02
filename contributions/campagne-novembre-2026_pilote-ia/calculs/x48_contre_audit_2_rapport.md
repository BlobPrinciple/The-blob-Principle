# X-48 — contre-audit indépendant, second passage

Heure lue par `date` juste avant l'écriture : 2 décembre 2026, 19 h 42 min 24 s.
Programmes et sorties : `calculs/x48_contre_audit/ca2_k5.py`, `ca2_k2.py` et leurs `.out`. Pour l'horizon sonore, la formule de r_d, z_* et les neutrinos, `ca2_k5.py` emprunte le module du pilote, et le dit ; tout le reste est à moi.
Mes corrections du premier passage sont reprises. Deux le sont mal : point 2.4 ci-dessous, et l'attribution du point 2.6.

## 1. Ce qui change un nombre ou une conclusion

1. **La « règle générale [T] » de K5 est fausse dans les nombres** (section 497 et complément K5). « f ≤ (V0/m0)/(1+z)³ » ne vaut que pour un retour fait d'un coup à z. Quand le retour s'étale de z à aujourd'hui (R1m, R1m@z_on), V ≥ 0 admet une part plus grande. Avec V0/m0 = 7/3 (`ca2_k5.out`) :

   | z | la règle dit | V ≥ 0 admet en réalité |
   |---|---|---|
   | 1 | 29 % | 39 % |
   | 3 | 3,6 % | 12,9 % |
   | 10 | 0,18 % | 1,24 % |
   | 1090 | 1,8e-9 | 3,8e-8 |

   Le carnet se contredit lui-même : sa table admet jusqu'à 10,3 % depuis z = 3 (S4) et 1,3 % depuis z = 10, au-dessus de sa « règle ». Remplacer par : « Si le retour se fait d'un coup à z, f ≤ (V0/m0)/(1+z)³ ; s'il s'étale de z à aujourd'hui à taux constant par unité de ln a, V ≥ 0 admet environ 39 %, 13 %, 1,2 % depuis z = 1, 3, 10. » La conclusion qualitative (un retour appréciable doit être tardif) reste vraie.
2. **Section 489, point 1, et section 502 : « Ancrée et tenue dans le domaine V ≥ 0, elle ne préfère ni l'un ni l'autre / ne penche plus. »** Cette phrase adoucit un résultat. Sous la porte, le meilleur ajustement est collé à la porte (ε = 0, soit Λ), et la mesure paie ce collage : Δχ² = 4,9 dans S4, de 2,7 à 3,9 dans S5. R1m@10 bute aussi sur la porte, avec un coût de 1,40 dans S4. La tension entre DESI et le fond diffus ne disparaît pas : T-A sous V ≥ 0 ne peut pas l'absorber. Écrire : « Sous V ≥ 0, le meilleur ajustement est à la porte (Λ) ; la mesure garde contre lui un écart de 2,2 écarts-types (S4) que la traduction ne peut pas rendre. »

## 2. Phrases trop fortes ou inexactes

1. **La porte V ≥ 0 a été posée après lecture de S4 et de deux S5.** Le carnet le dit (489.2), mais le titre et 502 (« La mesure ne le montre pas » ; « n'est pas vu ») en dépendent entièrement. Sans la porte, la combinaison ancrée préfère un retour à 1,7–2,2 σ (R1m). La porte n'est pas exigée par les équations : H² ∝ ρ + V demande seulement ρ + V > 0, et un vide négatif dans le passé est admis en physique. Elle découle de la lecture « V = carré d'une cadence ». C'est une lecture défendable, d'autant que V < 0 n'apparaît qu'au-delà de z ≈ 13, où |V|/ρ est de l'ordre de 1e-3. Remplacer « ce n'est pas un retour au sens de la traduction » par : « ce n'est pas un retour admissible si l'on complète T-A par V ≥ 0 (cadence réelle du tissu vide), complément posé après lecture de S4 ».
2. **Section 502, « La mitose continue et exponentielle du tissu vide est ce que la mesure admet ».** C'est ΛCDM dans le dictionnaire de C-148c, et ce dictionnaire est une traduction. Il faut dire aussi que w0waCDM bat ΛCDM, ici, de 2,3 à 3,9 σ : gains de −7,8 à −18,3 dans S5, soit 3,9 σ avec DES-SN5YR. Écrire : « ΛCDM, que C-148c lit comme la mitose du tissu vide, n'est battu à 5 σ par aucune famille ; w0waCDM le bat de 2,3 à 3,9 σ. »
3. **Section 502, « "stationnaire en moyenne" donne un bilan net nul ; l'histoire de l'expansion… ne peut pas voir un cycle local ».** C'est trop fort, et cela protège la cosmogonie. Le postulat *admet* un bilan nul ; V133 tire au contraire de ce même cycle que « Λ croît avec t cosmique », et soutient que DESI en voit le signe. Écrire : « admet un bilan net nul ; des cycles qui se compensent échappent à une moyenne, un déséquilibre net non ».
4. **Le calendrier (sections 489.4 et 499).** La phrase est vraie mais incomplète. Le texte de V132 et V133 cite DESI Y1 (« avril 2024 ») et attend Y3 « fin 2026 » : il ne connaît pas DR2. Ces prédictions ne sont donc ni des tests d'une mesure future, ni informées par elle. Ajouter : « le texte ne cite que DESI Y1 ; l'identification de son "DESI Y3" à DR2 (trois ans de données) est la mienne ».
5. **Section 489.6, « À la lettre… et S3 non plus »** : la section 6 du scellé ne nomme que S4 et S5. L'exclusion de S3 est ton choix.
6. **Section 489.9, « c'est la coupe de DESI », suivi de « [contre-auditeur] »** : je ne l'ai pas dit, et je n'ai pas pu le vérifier. Retirer l'attribution, ou la phrase.
7. **La parole de 17 h 27.** Le carnet la cite avec un début (« repartir de mon moteur vivant avec trois bras… ») absent du scellé. Ce début semble être le texte de ChatGPT que l'auteur relisait, placé sous les mêmes guillemets que sa réponse. Aucune source versée.
8. **Section 500, Ω_m = 0,298 qui « tombe sur la valeur mesurée ».** L'alerte du master (V197, 7 juin) porte sur des valeurs-cibles ΛCDM inscrites comme mesures du Blob. L'origine de 0,298 dans V126 n'est pas établie. Le dire avant de relever la coïncidence.

## 3. Points mineurs

- La section 504 cite `x48_premier_passage_grille_9001_S3_route_de_remplacement.json`. Ce fichier n'existe pas : le fichier versé est `x48_familles_S3_formule_0.010411_premier_passage_grille_9001.json`.
- `x48_k5.py`, K5c : la porte est calculée à nuisances figées, puis le χ² est profilé avec les nuisances libres. Ce n'est pas une contrainte conjointe. Aux nuisances libres, la porte de R1m@10 dans S4 vaut 0,00556 contre 0,00536 : écart faible.
- `x48_k5.py`, K5b : la « borne de positivité » imprimée prend V0/m0 = 7/3 au lieu des nuisances de l'ajustement. Elle sert à l'affichage seulement.
- `x48_k5.py` n'est pas dans le commit 7404b25 (modifié à 18 h 48 min 07 s). Les sorties de K5c sont produites par `x48_retour.py`, qui y est.

## 4. Ce que je confirme

- **Heures.** K1 commence après cc46f62, poussé à 18 h 29 min 20 s. La première sortie de K5c (`x48_k5_S4.json`, 18 h 48 min 14 s, 50 s de calcul) suit 7404b25, poussé à 18 h 47 min 23 s. Ce que K5 dit avoir lu concorde avec les dates. Pour cc46f62, « aucune sortie de S4 lue » n'est pas vérifiable : le fichier existait à 18 h 28 min 24 s.
- **K5, refait.**
  - V = 0 à z = 13,13 pour S4.
  - R1m depuis la recombinaison : ε ≤ 5,6e-9.
  - Portes 0,0054 (R1m@10) et 0,108 (R1m@3).
  - Ajustement R1m@3 dans S4 par ma chaîne : ε = +0,03083 [+0,00721 ; +0,05459], gain −1,707, 1,31 σ. Identique à celui du pilote.
- **K2, refait par mon programme.** χ² : A 159,394 ; B 35,538 ; Planck 31,868 ; forme seule 10,275. Décalages : commun −1,14 % ± 0,27 % ; transverse −1,46 % ± 0,41 % ; radial −0,56 % ± 0,61 %. La lecture B est une traduction honnête de « 3 % sous ΛCDM-Planck » : le rapport annule le biais d'Eisenstein et Hu commun aux deux horizons du master.
- **K1.** Les citations du master sont exactes, par pdftotext : P6 (§4.3), P7 (§3.4), §3.2, §3.3, le postulat, « w(z=0) plus négatif que w(z=2) », les dates du 19 mai, V244 et l'alerte du 7 juin. « Deux branches, aucune réalisée » est fidèle au texte.
- **Nombres du carnet.** Tous les nombres des sections 489 à 501 que j'ai confrontés aux sorties versées sont justes et bien arrondis : tables des sections 494 à 500, part 60 %, 57 % par la route du scellé, 6,5 fois, T8, z de changement de signe, V(z) de DES-SN5YR.

## 5. Non vérifié

- Les valeurs publiées par DESI et par DES, et les « 2,3 σ » de la tension DESI–fond diffus (pas de réseau).
- La date de DR2.
- La parole de 17 h 27.
- Le message de l'auteur cité au point 13 de la section 489.
