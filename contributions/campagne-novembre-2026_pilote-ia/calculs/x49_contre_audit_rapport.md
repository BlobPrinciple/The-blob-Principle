# X-49 — contre-audit indépendant, premier passage

2 décembre 2026, 21 h 13 (heure de `date`). Contre-auditeur : instance indépendante du pilote. Je n'ai modifié aucun fichier du pilote ; rien n'est commité ni poussé ; rien n'est installé. Mes fichiers : ce rapport, `x49_contre_audit/ca_k7.py` et sa sortie `x49_contre_audit/ca_k7.out`.

Objet : le scellé `x49_le_falsificateur_w_egal_moins_un_a_la_lettre_prediction.txt` (commit 0839082), `x49_falsificateur.py`, ses deux lots, `x49_lecture.py`, `x49_falsificateur.out`, le carnet X-49 (sections 506 à 514), `REGISTRE_DES_FALSIFICATEURS.md` et les ajouts aux quatre synthèses.

## Verdicts

**A. Antériorité : tenue.** Le scellé et `x49_falsificateur.py` sont dans le commit 0839082 (20 h 27 min 04 s), poussé avant les lots (créés à 20 h 27 min 16 s, finis à 20 h 28 et 20 h 30) ; `git diff 0839082` est vide pour les deux fichiers. Les deux JSON versés sont identiques octet pour octet à ceux des lots. `x49_lecture.py` et `x49_falsificateur.out` sont écrits après le calcul (20 h 42) : le carnet le déclare (« Colonne ajoutée à la lecture après le calcul, hors scellé »). Le scellé déclare avoir vu tout X-48 : il n'est pas aveugle, et le carnet le dit. Un effet à noter, que le carnet corrige (506.4) : en reléguant S3 à S5 (section 2.3, ancrage « étrangère à la cosmogonie »), le scellé écartait justement les combinaisons qui portent les plus grands écarts (3,17 au plus, contre 1,93 sans univers primordial).

**B. Recalcul indépendant de K7a et K7b : conforme.** Mon programme n'importe pas `x49_falsificateur.py` ni `x48_retour.py` pour S1 et S2 (lecteurs de données et distances de mon contre-audit X-48, Ωm profilé, cinq départs par ajustement, contrainte w(2) = −1,001 minimisée depuis quatre départs). Pour l'ancré, ma chaîne de X-48 (second passage), l'énergie sombre réécrite ; j'emprunte au module du pilote r_son, rd_formule, z_star, omega_nu et le calage, et rien d'autre : l'ancré n'est donc pas indépendant pour ces cinq fonctions.

| Combinaison | K7a w(2) | écart | gain CPL | K7b w_bas / w_haut | écart | gain paliers |
|---|---|---|---|---|---|---|
| S1 | −1,990 | −1,705 | −4,652 | −0,425 / −0,117 | +1,897 | −4,772 |
| S2:desy5 | −1,266 | −1,095 | −13,516 | −0,762 / −0,401 | +1,390 | −12,440 |
| S4 | −1,544 | −2,862 | −8,233 | −0,960 / −1,428 | −2,284 | −5,271 |
| S5:union3 | −1,350 | −3,168 | −14,031 | −0,922 / −1,482 | −2,703 | −9,633 |

Toutes ces valeurs redonnent celles des lots au dernier chiffre affiché. Conventions vérifiées : écart = racine de (χ² sous w(2) = −1,001, le reste libre) − χ² du meilleur, signé ; bornes de DESI pour w0waCDM ; paliers à z = 1, bornes −3 et 1, densité continue ; « sigma » à deux paramètres par norm.isf(chi2.sf(Δχ², 2)/2). Minima manqués : aucun ; les cinq départs finissent au même χ², sauf un départ de S2:desy5 en w0waCDM qui reste à 1654,25 (bord w0 + wa < 0), sans effet sur le meilleur. S2:union3 lancé n'a pas fini en vingt minutes (départs bloqués, je crois, dans une région hors bornes) : non contrôlé, ce que je déclare. Les intervalles à un écart-type de S1 et S2 ne sont pas recalculés.

**C. F-01 à la lettre : copie fidèle ; lecture juste sur les trois conditions ; deux faits publiés mal dits ou manquants.** La copie versée est la source plus deux lignes d'en-tête (diff). Recherches web de ce soir :
- DESI DR2 (arXiv:2503.14738) : 3,1 σ avec le fond diffus, 2,8 à 4,2 σ selon les supernovas : confirmé (le résumé ne donne que la fourchette ; la ventilation par jeu n'est pas dans le résumé).
- DES sans DESI (arXiv:2503.06712) : 3,2 σ avec Planck, 2,8 σ pour BAO + SN + BBN + θ* ; DESI n'entre dans aucune combinaison de tête (seulement en annexe) : confirmé. La date de version (3 février 2026) n'est pas vérifiée par moi.
- Communiqué de Fermilab du 17 avril 2026 : premiers résultats sur l'énergie sombre du relevé de cinq ans « expected in 2027 » : confirmé. Aucun résultat cosmologique de DESI DR3 trouvé par moi non plus.
- arXiv:2611.16510 : vue d'ensemble de Euclid DR1, daté du 13 novembre 2026 ; la publication DR1-Foundation est du 12 novembre ; les analyses cosmologiques « are added in June 2027 ». **Euclid DR1 est donc publié ; ce sont ses analyses cosmologiques qui ne le sont pas.** La ligne de tenue du carnet (« ni DR3 ni Euclid ne sont publiés ») et le rapport (« ni l'un ni l'autre n'est publié ») disent faux.
- **Manque :** DES-Dovekie publié (arXiv:2511.07517, Popovic et al., collaboration DES) : DESI DR2 + fond diffus + DES-Dovekie, 3,2 σ, « reduced from 4,2σ for DES-SN5YR ». C'est le fait publié qui touche la condition 2 (la combinaison la plus forte tombe à 3,2) et la tenue (biais documenté, partiel). Le carnet ne donne que sa propre chaîne (3,87 → 2,88 ; 3,25 → 2,20, que je retrouve).

Condition 3, « le seuil est atteint dans une combinaison sur deux ; sans effet tant que les deux premières ne sont pas remplies » : juste à la lettre (3,2 ≥ 3, même sens, sans DESI). Le carnet ajoute à raison « portée par sa seule compilation de supernovas » ; il manque que cette compilation est aussi celle qui porte le 4,2 σ de DESI, et que sa recalibration la réduit. Je n'ai pas vérifié si la combinaison à 3,2 σ de DES utilise l'ancien étalonnage. La tenue est bien lue (« non »).

**D. Jugements.** Les neuf points « faux ou manque » de 506 : exacts ; complets à ceux des corrections ci-dessous près. Le « oui » (507) n'est pas surlu : le carnet dit ce qu'il ne dit pas (taux, époque, bilan, matière noire). V ≥ 0 tiré du §16.2 : lecture du pilote, déclarée. CAMB (506.8) : honnête ; rien n'est contourné. Le régime mixte « entre le 27 mai et le 27 septembre » (510) : fidèle aux textes du master cités en X-48, section 491 (« brouillée par la conversion » est bien au master).

**Faux : le « bilan net nul » (510, 512 ; RAPPORT, VERROUILLAGE, ligne E10).** Dans la traduction T-A, w = −1 constant sur 0 ≲ z ≲ 2,5, ce que F-01 grave, équivaut à V constant, donc à Q = 0 à chaque instant de cet intervalle. Un bilan net nul (un retour puis une création qui se compensent) donne w ≠ −1 : c'est précisément ce que X-48 trouve à deux époques. La condition est plus forte que ce que le texte écrit, et le texte laisse croire qu'une compensation garderait la position. De plus, les nombres 0,75 et 1,8 à 3,0 éprouvent la seule famille à taux constant (R1m, ε = 0) : le carnet le dit (« À taux constant »), les synthèses l'omettent.

**Présenté plus fort que le texte : la clause de non-échappatoire.** Elle vise à la lettre le patchwork de poches (« notre poche est en phase descendante »). L'étendre aux lectures de X-48 par l'échange est une lecture du pilote, plausible (E10 lie poches, cycle et retour au simplexe) ; le carnet l'étiquette en 510 (« constat du pilote »), mais le RAPPORT, la note E6 et le VERROUILLAGE l'énoncent comme un fait.

**Présenté plus fort que le calcul : « avec deux paliers ... la préférence ne disparaît pas ... ancrée, elle baisse sans s'annuler, 0,70 à 3,45 ».** Dans S3, 0,70 σ (gain −1,45) : la préférence y a pratiquement disparu. Et deux paliers ne sont pas la « reconstruction non paramétrique » de F-01, qui vise des résultats de collaborations.

**Point 4 (506.4).** La position de septembre est rapportée sans guillemets depuis le Projet, non versée : invérifiable au laboratoire, et le vérificateur `citations49.py` contient en dur le texte de la note du 24 septembre (vérification circulaire). La conclusion « trop fort » tient sans elle, sur la ligne versée de la grille (« contrainte : fond diffus uniforme à 10⁻⁵ »). Acceptable si c'est marqué invérifiable ; sinon à retirer. Le carnet ne charge pas la cosmogonie à tort : il ne compte pas ma chaîne pour F-01 et refuse la confirmation.

**E. Nombres et citations : conformes, sauf les points ci-dessus.** Tous les nombres de 508 et 509 redonnent `x49_falsificateur.out` et les lots ; ε = −0,064 [−0,148 ; +0,021], 0,75 et 1,8 à 3,0 sont ceux de X-48 (section 495) ; 1,69–3,09, 1,66–3,25, 0,70–3,45, 1,46–3,87 et les réductions 3,87 → 2,88, 3,25 → 2,20 se recalculent depuis les gains publiés au carnet ; w constant 1,11 à 3,30 et 0,08 à 2,07 sont dans l'out (K7c) ; « à 1,1 près » vaut 1,08. `citations49.py -v` : 23 citations, 0 absente ; mais « oui », « bot », « à tester » se trouvent partout, et la parole de l'auteur (20 h 19) ne se vérifie que contre les fichiers du pilote. Citations du master (« Si la mesure donne… », « retiré du registre… ») : présentes dans le texte du PDF. Heures : aucune heure du carnet ne précède son fichier.

**F. Hygiène : propre.** La recherche de chemins locaux, d'identifiants et de jetons ne trouve rien dans les fichiers nouveaux ou modifiés, les miens compris. Aucun `__pycache__`.

**G. Synthèses (témoin présent, 20 h 50).** La correction de la note E6 et de l'ajout X-48 au verrouillage est fidèle ; l'ancienne phrase est retirée et citée dans une note de correction datée. Aucun état ne change ; les comptes sont inchangés. LISEZ-MOI : « Quarante-sept carnets » juste (47). **Faux : « 420 programmes Python »** : l'arbre en compte 422 du pilote (421 suivis, dont `x49_falsificateur.py`, plus `x49_lecture.py`), 423 avec le mien. **Manque : `calculs/INDEX.md` n'a aucune entrée X-49** (inchangé depuis 20 h 12).

## Corrections exigées

1. « Bilan net nul » (carnet 510 et 512, RAPPORT, VERROUILLAGE, ligne E10) : remplacer par « aucun échange à aucun instant sur 0 ≲ z ≲ 2,5 (Q = 0) » ; dire qu'un bilan net nul ne suffit pas.
2. Synthèses : rattacher 0,75 et 1,8 à 3,0 à la seule famille à taux constant, sans univers primordial.
3. Euclid : « ni DESI DR3 ni les analyses cosmologiques d'Euclid (annoncées pour juin 2027) ne sont publiées » ; Euclid DR1 l'est depuis le 12 novembre (carnet 508, ligne de tenue ; RAPPORT).
4. Ajouter le fait publié DES-Dovekie (arXiv:2511.07517) : 4,2 → 3,2 σ avec DESI DR2 et le fond diffus ; à la condition 2 et à la tenue.
5. Condition 3 : ajouter que la compilation qui porte le 3,2 σ de DES est aussi celle du 4,2 σ de DESI, et déclarer quel étalonnage elle utilise.
6. Clause de non-échappatoire appliquée à l'échange : étiqueter [lecture du pilote] dans le RAPPORT, la note E6 et le VERROUILLAGE.
7. Carnet 508 : « ancrée, elle baisse sans s'annuler » : dire que dans S3 (0,70 σ) elle a pratiquement disparu.
8. Point 4 (506.4) : marquer la position rapportée du Projet « non vérifiable au laboratoire » (ou la retirer) ; la conclusion tient sur la ligne versée de la grille.
9. LISEZ-MOI : corriger « 420 programmes Python » (422, 423 avec le contre-audit).
10. `calculs/INDEX.md` : ajouter les entrées X-49 (scellé, programme, lots, lecture, sortie, contre-audit).

## Ce qui reste à déclarer

- S2:union3 et les intervalles à un écart-type ne sont pas recalculés par moi ; l'ancré emprunte cinq fonctions au module du pilote.
- La date de version de arXiv:2503.06712 et la ventilation 2,8 / 3,8 / 4,2 par jeu de supernovas ne sont vérifiées que par des sources secondaires (le pilote) ; le résumé de DESI ne donne que la fourchette.
- La parole de l'auteur de 20 h 19 n'est vérifiable que par l'auteur.
- Une recherche qui ne trouve pas DESI DR3 constate une absence au 2 décembre ; elle ne la prouve pas.
