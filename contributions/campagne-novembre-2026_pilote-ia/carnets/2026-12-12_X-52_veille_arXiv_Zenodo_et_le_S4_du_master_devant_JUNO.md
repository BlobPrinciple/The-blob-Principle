# X-52 — Veille du 12 décembre 2026 (arXiv, Zenodo, mesures) et le S₄ du master devant la mesure de JUNO

TOE démontrée : NON. Portes physiques : 0/7. Aucun verrou fermé.

Paroles de l'auteur. 11 décembre 2026, 23 h 35 : « Ok à toi de jouer. Fais un tour d'horizon de toutes les découvertes et nouveautés arXiv et zenodo pour tout ce qui pourrait nous être utile et donné 200% pour verrouiller la toe du blob. »

## 543. Les limites d'abord

1. **Aucun verrou ne bouge.** La veille apporte une mesure qui met un chiffre sur une lecture d'une phrase du master, des théorèmes voisins de la trame et une carte des issues pour le quantique. Rien de cela ne dérive une loi physique du Blob.
2. **Une attente du scellé est fausse.** W3 annonçait 7 classes de motifs complets ; le programme en trouve 8. J'avais compté le tri-bimaximal et son transposé pour un seul motif ; aucune permutation de lignes et de colonnes ne passe de l'un à l'autre. Le reste de W3 tient : 5 classes pour des neutrinos de Majorana, toutes exclues sans appel.
3. **Le scellé ne protégeait pas un pronostic à l'aveugle.** Avant de sceller, j'avais lu la mesure, la littérature par résumés, et fait le calcul de tête. Le scellé (commit 2f1f178, 12 décembre, 10 h 35) fixe la méthode, les entrées et les critères de lecture ; il le dit lui-même.
4. **La lecture à symétries résiduelles est une hypothèse du pilote [H], empruntée à la littérature. Le master ne la pose pas.** Son point fixe est celui où S₄ est exacte, et il écrit que « rien n'y brise S₄ ». Un seul point fixe laisse le même sous-groupe aux deux secteurs et ne prédit aucun mélange ; la littérature le dit des modèles à un seul module (arXiv:2511.16348). Le calcul suppose deux sous-groupes différents, un par secteur, et les parcourt tous. Rien dans le Blob ne dit lequel la nature retient, ni que la brisure se fait ainsi. Le scellé et la première rédaction de ce carnet prêtaient cette lecture à EG.3 ; le contre-audit l'a relevé.
5. **Le calcul ne couvre pas toutes les brisures.** Il parcourt les cas où le secteur des leptons chargés garde un sous-groupe qui fixe les trois familles, et où celui des neutrinos garde un tel sous-groupe ou un demi-tour. Il ne parcourt pas les cas où les leptons chargés ne gardent qu'un demi-tour (une ligne fixée ; le contre-auditeur les a testés, aucun ne tient à 3σ), ni ceux où chaque secteur ne garde qu'un demi-tour (un seul élément de |U|² fixé ; non examinés), ni les symétries CP généralisées.
6. **Le triplet des leptons est supposé être celui des trois cycles de T³.** Le master (EG.2) parle de trois familles ; il ne démontre pas que les leptons forment ce triplet.
7. **Presque toute la littérature n'est lue que par résumés**, rendus par un outil qui résume la page alphaXiv de chaque article. Lus en entier : arXiv:2609.26834, arXiv:2603.22381, arXiv:2611.40843. Lus par extraits : arXiv:2511.16348, arXiv:2609.37895. Les valeurs de NuFIT 6.1 sont prises d'un article qui les cite (arXiv:2608.19691 ; d'après ma lecture, la variante qui inclut les données atmosphériques ; non recoupé) ; un autre article cite un intervalle à 3σ un peu plus large pour θ23 (0,432 à 0,587 en sin²θ23, arXiv:2610.28143).
8. **Faits que le contre-audit n'a pas pu recouper**, et qui ne reposent donc que sur ma lecture : JCAP09(2026)145 ; la phrase de la présentation du DOE sur DR3 ; les deux articles d'A&A sur Euclid ; arXiv:2305.05742, 2306.02674, 2611.37122, 2604.05641, 2110.03388, 2408.14391, 2610.34496, 2611.40067, 2609.00848, 2610.37854, 2603.22381, 2505.02807, 2611.41339, 2511.19408, 2512.03809, 2601.18781, 2608.19691, 2608.26547 ; les références d'Aubin ; le *Blob computing* de 2004 ; les trois enregistrements Zenodo.
9. **Le tour de « toutes les découvertes » n'est pas tenu.** Couverts : énergie sombre, mélange et masses des neutrinos, Koide, univers jumeaux, bissection, complexes simpliciaux croissants, réécriture de graphes, triangulations causales, ensembles causaux, gravité tirée de l'entropie, fondements quantiques, théorie de la viabilité. Non couverts : tension de Hubble, matière noire, ondes gravitationnelles, collisionneurs, jauge (V6), et tout ce que mes mots-clés n'ont pas ramené.
10. **Zenodo n'a été sondé que par un moteur de recherche généraliste** restreint au domaine zenodo.org. Son index est partiel : la requête sur le nom du Blob n'y trouve pas le dépôt de l'auteur, qui existe (le DOI 10.5281/zenodo.23188586 renvoie vers l'enregistrement 23914038). Je n'ai pas lu cette page : son ouverture demandait une autorisation restée sans réponse. Les dépôts voisins du § 550 ne sont connus que par l'extrait du moteur.
11. **JUNO seul pour θ12**, sans ajustement global ; corrélations négligées ; corrections radiatives et corrections venues des leptons chargés non traitées, et je n'ai pas vérifié qu'elles sont petites. Le contre-audit a refait l'épreuve avec la covariance des trois entrées : aucune conclusion ne change.
12. **La relation d'Alikhanov** (annexe) n'est pas une prédiction à l'aveugle. Elle a été posée par I. Alikhanov (arXiv:2601.18781, janvier 2026 d'après son numéro), après les premières données de JUNO. Les valeurs de JUNO à 207,2 jours sont venues ensuite. D'après le résumé de la page que j'ai lue après le premier passage du contre-audit, la relation y est dite en accord avec les meilleurs ajustements globaux récents, et JUNO y est présenté comme l'épreuve à venir ; ce point n'est pas recoupé. Je n'ai pas lu la première version de l'article.
13. **L'échéance est un ordre de grandeur** : incertitude supposée décroître comme l'inverse de la racine du temps, erreurs systématiques ignorées. L'écart à 0,5 % vaut 9,4σ dans mon calcul, qui propage l'incertitude de θ13, et 9,8σ dans celui du contre-auditeur, qui ne la propage pas.
14. **Deux ajouts au programme après le scellé**, marqués comme tels dans la sortie : la comparaison aux premières données de JUNO (0,3092 ± 0,0087), pour recouper un énoncé de la littérature ; la nature du demi-tour à l'origine de chaque colonne. Ils ne touchent à aucune attente scellée.
15. **Le rapprochement entre les trois cycles de T³ et les trois canaux du tétraèdre (C-17) est une lecture**, pas un résultat : c'est la même action de S₄ sur trois objets, rien ne dit que ce sont les mêmes objets physiques.
16. **Citations.** Les paroles de l'auteur (en tête, et reprises en partie à la limite 9) viennent de la conversation de travail. Deux citations viennent de sources extérieures, reprises des extraits rendus par mes outils : celle de la présentation du DOE (§ 545), que le contre-audit n'a pas recoupée, et celle de J.-P. Luminet (§ 546), qu'il a confirmée.
17. **Trois dates sont incertaines.** arXiv:2608.26547 : 27 août 2026 pour l'index, 28 novembre pour sa page. arXiv:2612.15935 : 10 décembre pour ma lecture, 11 pour celle du contre-auditeur. arXiv:2601.18781 : janvier 2026 d'après son numéro, octobre 2026 sur la page lue, sans doute une révision.

## 544. Ce qui a été cherché, et comment

Du 11 décembre au soir au 12 décembre en fin de matinée. Outils : recherche par thème dans l'index alphaXiv, recherches sur le web (dont plusieurs restreintes à zenodo.org), lecture des pages de résumé des articles retenus.

Avant de chercher : relecture des sept verrous (VERROUILLAGE_TOE_V2, § 2), du registre des falsificateurs, de la veille du 26 novembre, et recherche dans le dépôt et dans le master de ce qui s'y trouve déjà.

Déjà au master, donc pas présenté ici comme neuf : la dérivation de S₄ et son raccord au programme de saveur modulaire (EG.2, EG.3) ; Boyle, Finn et Turok ; la borne de Tsirelson approchée puis obtenue dans le modèle d'opérateur (DP.3, DP.4).

Absents du master V346 et des textes du dépôt, recherche des mots faite le 12 décembre : Aubin, Wolfram, Alikhanov. Le mot JUNO ne se trouve dans aucun texte ; deux anciens PDF le contiennent par hasard dans leurs flux compressés. La confrontation aux données de mélange que EG.4 annonce n'a jamais été faite au laboratoire.

## 545. F-01, l'énergie sombre : état au 12 décembre 2026

**État : OUVERT, inchangé depuis X-49.**

| Fait | Source et date | Ce que cela fait à F-01 |
|---|---|---|
| DESI DR2, forêt Lyman-α en forme complète : préférence pour une énergie sombre qui évolue à 2,7σ (DESI et fond diffus), 3,2σ avec les supernovae ; l'écart entre DESI et le fond diffus passe de 2,4σ à 2,2σ | Collaboration DESI, arXiv:2607.27410, soumis le 29 juillet 2026 | Sous 5σ : la condition 1 de réfutation n'est pas remplie |
| DESI DR3 : aucun résultat cosmologique trouvé | Mes recherches des 11 et 12 décembre ; présentation du DOE de décembre 2025 : « DESI Data Release 3 (DR3) will be available late 2026/early 2027 » | La mesure qui peut trancher n'est pas sortie |
| Euclid : première livraison de données en novembre 2026 ; aucune contrainte cosmologique tirée de ces données trouvée ; l'article sur les décalages photométriques n'en donne pas | arXiv:2611.15987, 13 novembre 2026 ; prévisions et chaîne d'analyse : A&A 715, A98 et A258 (2026) | La sonde indépendante de la condition 3 n'a pas encore parlé |
| Forêt Lyman-α d'eBOSS, spectre à une dimension : un test qui ne passe pas par les oscillations acoustiques ; données compatibles avec une constante cosmologique et avec le signal le plus faible ; le signal le plus fort défavorisé | García Escudero et al., arXiv:2612.15935, décembre 2026 (résumé) | Sonde indépendante de DESI, analyse d'auteurs ; pas de préférence à 3σ |
| DESI DR1, spectre de puissance et bispectre des galaxies : w0 = −0,62 ± 0,29, wa = −1,34 ± 0,82, compatible à 2σ avec une constante | JCAP09(2026)145 | Regroupement des galaxies seul : pas de signal |
| Dans l'analyse DR1, retirer les 194 supernovae proches ramène le gain à Δχ² = −0,9 ; pour DR2, oscillations acoustiques et fond diffus seuls préfèrent déjà une évolution | I. D. Gialamas, arXiv:2611.40843, 30 novembre 2026 (lu) | La robustesse aux supernovae (condition 2) reste discutée |

**Alerte de calendrier.** La clause de non-échappatoire de F-01 demande qu'une prédiction quantitative de w(z) soit gravée **avant** la publication de DESI DR3 pour que le patchwork de poches puisse être invoqué ensuite. DR3 est annoncé pour la fin de 2026 ou le début de 2027. À ce jour, aucune prédiction de ce genre n'est gravée.

## 546. Ce que la veille apporte, verrou par verrou

Chaque ligne : le fait et sa source ; puis ce que cela sert, ou menace. Sauf mention, lu au niveau du résumé.

**V1 — Espace-temps.**

- *Clôture de la bissection de Maubach et Traxler* (L. Diening et J. Storn, arXiv:2612.03622, 2 décembre 2026). Le nombre total de coupes qu'entraîne la conformité est borné par un multiple du nombre d'éléments marqués ; les constantes dépendent de la dimension, du nombre de couleurs de départ et de la valence initiale maximale, pas de la régularité des formes. C'est une borne sur le total, pas sur chaque étape. *Pourrait servir* : la règle de la trame 3-2-1 est celle de Maubach (C-136c). Le rattrapage de conformité de X-51 n'est pas un raffinement par marquage ; il pourrait s'y ramener. Non vérifié.
- *Gradation deux en toute dimension* (Diening, Storn, Tscherpel, arXiv:2305.05742, 2023) ; *départ depuis toute triangulation conforme* (Diening, Gehring, Storn, arXiv:2306.02674). Même famille de théorèmes ; non exploités ici.
- *Couper la plus longue arête peut dégénérer.* En dimension 3, un arbitrage quelconque des égalités ne garantit pas la non-dégénérescence (S. Korotov, arXiv:2608.23139, août 2026). En dimension 3 et au-delà, d'après le résumé d'un second article que le contre-audit n'a pas recoupé (Korotov et Křížek, arXiv:2611.37122, novembre 2026). *Sert* : pour des tétraèdres quelconques, une règle qui regarde la longueur ne garantit pas les formes ; la règle de génération les garantit (Stevenson 2008, déjà en X-51). Je n'ai pas vérifié si, dans la trame du laboratoire, le fil désigné est aussi la plus longue arête.
- *Complexes simpliciaux déterministes* (Dorogovtsev et Krapivsky, arXiv:2507.07402, juillet 2025). Croissance depuis un seul sommet, chaque simplexe recevant un nouveau sommet à chaque pas : le nombre de simplexes croît plus vite que n!. La dimension de Hausdorff est infinie dans toutes leurs versions ; seule la dimension spectrale devient finie quand la dimension des simplexes ajoutés est bornée. *Sert* : même constat que l'énoncé abstrait prouvé devant Lean en X-51 (`pas_de_dimension_finie`). Leur règle n'est pas la mitose du Blob.
- *Réécriture causale de graphes* (P. Arrighi, M. Costes, L. Maignan, arXiv:2609.25188, septembre 2026). Des règles locales appliquées sans horloge commune ; l'ordre est porté par des arêtes orientées qui se réécrivent elles-mêmes ; la localité est prouvée pour toute suite valide ; un exemple de dilatation du temps. *Sert* : un cadre pour refaire X-51 sans l'horloge commune que j'y ai posée.
- *Triangulations dynamiques causales* (Ambjørn et Loll, arXiv:2604.05641, avril 2026). Un univers émergent compatible avec de Sitter, une dimension spectrale proche de 2 à courte échelle, des indices d'un point fixe ultraviolet. *Sert* : des repères chiffrés auxquels mesurer la trame.
- *Boosts de Lorentz discrets entre graphes-réseaux à quatre dimensions* (G. Leuenberger, arXiv:2110.03388, 2021). Piste pour la limite lorentzienne.

**V2 — Gravitation.**

- *Gravité tirée de l'entropie* (G. Bianconi, arXiv:2408.14391 ; arXiv:2610.34496, 25 octobre 2026 ; arXiv:2611.40067, 29 novembre 2026). Relativité générale retrouvée en champ faible ; un terme constant identifiable à la constante cosmologique, dont la valeur ne peut pas être prédite, et un terme dynamique. Programme voisin, en théorie des champs et non sur un tissu discret. *Ne dérive rien du Blob.* Un terme dynamique mesurable irait contre F-01 ; les résumés ne disent pas s'il l'est.

**V3 — Quantique.**

- F. Giacosa (arXiv:2612.04518, 2 décembre 2026) : si réglages et résultats sont tous prédéterminés, on retrouve le cadre de Bell tant que les variables cachées sont indépendantes ; renoncer à l'indépendance de la mesure permet de violer Bell, et aussi de dépasser les corrélations quantiques.
- N. Argaman (arXiv:2609.00848, septembre 2026) : des variables locales dans l'espace-temps qui dépendent des entrées passées et futures ; l'état quantique y est une connaissance.
- F. Del Santo et N. Gisin (arXiv:2610.37854, octobre 2026) : revue des interdits au-delà de Bell, dont le réseau en triangle à sources indépendantes, où il n'y a aucun choix de mesure.
- *Sert, et menace.* C-62 établit qu'un Blob classique et local ne dépasse pas la borne de Bell. L'idée évoquée par l'auteur le 10 décembre, un tout assez lié pour que rien ne se fasse sans lui, a un nom dans cette littérature : renoncer à l'indépendance, de la mesure ou des sources. Son prix est connu : laissée à elle-même, cette issue permet des corrélations plus fortes que le quantique. Le master obtient la borne de Tsirelson par l'unitarité, dans son modèle d'opérateur (DP.4). Une voie « tout est lié » devrait la retrouver sans la poser. Et dans le réseau en triangle, il n'y a pas de réglage à corréler : parmi les hypothèses d'indépendance, seule celle des sources y reste à abandonner.

**V4 — Matière, naissance jumelée.**

- *Boyle, Finn et Turok* (arXiv:1803.08928 ; Physical Review Letters 121, 251301, 2018). Point laissé en attente dans les notes de relecture des livres, vérifié ici au niveau du résumé. Ce qu'ils affirment : l'univers d'après le big bang est l'image CPT de celui d'avant ; une paire univers et anti-univers ; un vide unique choisi par CPT ; un neutrino droit stable de 4,8 × 10⁸ GeV comme matière noire ; des neutrinos de Majorana dont le plus léger est sans masse ; pas d'ondes gravitationnelles primordiales de grande longueur d'onde.
- *Chaichian, Gogberashvili, Mnatsakanova, Tsiskaridze* (arXiv:2603.22381, 2026, lu) : un univers créé en paire à coordonnées renversées, CPT respectée globalement et violée localement ; asymétrie baryonique estimée à 10⁻⁹ pour des paramètres choisis.
- *J.-P. Luminet* (arXiv:2609.26834, septembre 2026, lu) : revue. Trois lignées à ne pas confondre : symétrie de Sakharov, gravité à deux métriques, masse négative. Le modèle Janus n'a pas de preuve générale de cohérence. Une piste testable : une paire d'univers intriqués laisserait une marque aux grandes échelles du fond diffus (Chen, Lin, Lin, Yeom, arXiv:2505.02807). Sa norme : « A narrative connects ideas. A theory connects equations. »
- *Sert, et menace.* La cosmogonie pose que « Matière et antimatière naissent ensemble au tétraèdre » (C1 de la validation). Ses voisins annoncent des signatures : neutrino le plus léger sans masse, absence d'ondes primordiales, marque dans le fond diffus. Aucune n'est dérivée du Blob. Ce sont des cibles où porter la cosmogonie ; la norme de Luminet est celle qu'elle devra passer.

**V5 — Spectre.** Voir § 547 à § 549. S'y ajoutent :

- *Le tri des groupes de saveur devant JUNO existe dans la littérature*, avec les premières données : S. T. Petcov et A. V. Titov (arXiv:2511.19408, novembre 2025) pour A₄, S₄ et A₅ ; Ding, Li, Lu et Petcov (arXiv:2512.03809, décembre 2025). Ce carnet refait ce tri pour le seul S₄ du master, avec la mesure à 207,2 jours.
- *Points fixes modulaires* (Shang, Lu, Ding, King, arXiv:2601.09598, janvier 2026) : modèles aux points fixes, groupes S₄′ et A₅, règles de somme au-delà de TM1, confrontées à JUNO présent et projeté. C'est le programme auquel EG.3 raccorde le Blob.
- *Relation d'Alikhanov* (I. Alikhanov, arXiv:2601.18781 ; A. Strumia, arXiv:2610.10696 ; S. Saad, arXiv:2610.28143) : Δm²21/Δm²31 = 17 − 12√2 en ordre normal ; des textures de masses la réalisent, l'une avec un neutrino sans masse. Une cible de plus à côté du cône de Koide, non dérivée.
- *V. Barger* (arXiv:2609.09262, septembre 2026, auteur unique) : les rapports de masses sélectionneraient le niveau modulaire quatre, donc S₄, le groupe que le master dérive. Convergence à noter, pas une validation.

**V6 — Jauge.** Rien cherché, rien trouvé.

**V7 — Prédictions.** F-01 : § 545. Un candidat : § 548.

## 547. Le S₄ du master devant JUNO : la mesure et le calcul

**La phrase du master (EG.4).** « tout motif de mélange observé doit être compatible avec une brisure de S₄ ». Le master ne dit pas quelle brisure. À son point fixe, S₄ est exacte et aucun mélange n'est prédit ; les hiérarchies viendraient de petites déviations (EG.3).

**L'hypothèse du pilote [H].** Une lecture contraignante, courante dans la littérature : chaque secteur garde un sous-groupe, différent de l'autre. Le secteur des leptons chargés garde G_e, celui des neutrinos garde G_ν, et le mélange est le passage d'une base propre à l'autre. Dans les modèles modulaires, cela demande deux points fixes différents (limite 4).

**La mesure.** Collaboration JUNO, arXiv:2609.37895, 29 septembre 2026 : 207,2 jours de données, 8 294 candidats. sin²θ12 = 0,3036 ± 0,0064, soit 2,1 % ; Δm²21 = (7,388 ± 0,078) × 10⁻⁵ eV² ; Δm²31 = +2,509 (+0,027/−0,025) × 10⁻³ eV². Avec les contraintes des expériences à longue distance, l'ordre normal est favorisé à 2,1σ au moins (unilatéral). Valeurs recoupées par l'exposé de la collaboration du 15 juillet 2026, par un extrait du texte, et par le contre-audit. Autres entrées : Daya Bay, sin²2θ13 = 0,0851 ± 0,0024 ; NuFIT 6.1 pour θ23 et δ (limite 7).

**Le calcul** (`calculs/x52_s4_melange.py`, sortie `x52_s4_melange.out`).

1. **Le groupe [M].** Les 24 matrices de permutation signées de déterminant +1 ont pour ordres 1, 2, 3, 4 en nombres 1, 9, 8, 6 : le compte de EG.2.
2. **Les sous-groupes qui fixent trois familles [M].** Onze : 4 cycliques d'ordre 3, 3 cycliques d'ordre 4, 4 groupes de Klein dont 1 distingué. Les 9 sous-groupes d'ordre 2 ne fixent qu'une direction : 3 demi-tours autour d'un des trois cycles, 6 demi-tours qui échangent deux cycles.
3. **Motifs complets [M]** (les deux secteurs gardent un sous-groupe qui fixe trois familles). 8 classes. Toutes exclues sans appel par la ligne de l'électron : le plus petit écart est 34,7σ. Le tri-bimaximal en fait partie, exclu par θ13.
4. **Motifs à une colonne [M]** (les neutrinos ne gardent qu'un demi-tour). 5 classes.

| Colonne fixée | Origine | Meilleur écart à la mesure | Lecture |
|---|---|---|---|
| (2/3, 1/6, 1/6), en première colonne : TM1 | G_e d'ordre 3 ; neutrinos gardant un demi-tour qui échange deux cycles | 2,32σ | en tension |
| (1/3, 1/3, 1/3), en deuxième colonne : TM2 | G_e d'ordre 3 ; neutrinos gardant un demi-tour autour d'un cycle | 5,80σ | exclu sans appel |
| (1/2, 1/4, 1/4) | G_e d'ordre 4 ou de Klein | 7,50σ | exclu sans appel |
| (1/2, 1/2, 0) | tous types | 28,88σ | exclu sans appel |
| (1, 0, 0) | G_e d'ordre 4 ou de Klein | 34,67σ | exclu sans appel |

5. **En clair [M].** TM1 impose sin²θ12 = 0,31851 ± 0,00044 ; JUNO mesure 0,3036 ± 0,0064 : 2,32σ. Avec les premières données de JUNO, l'écart était 1,07σ. TM2 : 5,80σ. La valeur 1/3 du tri-bimaximal est à 4,65σ sur θ12 seul.
6. **La phase [M].** Pour TM1, les deux autres entrées de la colonne sont atteignables sur tout l'intervalle à 3σ de θ23. Au meilleur ajustement, δ = 262,4° ; l'autre solution, 97,6°, est hors de l'intervalle à 3σ de δ. Sur l'intervalle de θ23, δ va de 253,2° à 292,2°.
7. **L'échéance [M, puis estimation].** À 0,5 % sur sin²θ12, l'objectif de JUNO à six ans, TM1 serait à 9,4σ si la valeur centrale ne bougeait pas. Le seuil de 5σ demande 0,97 %, soit de l'ordre de 976 jours de données (estimation, limite 13).
8. **Annexe [M].** Δm²21/Δm²31 = 0,029446 ± 0,000444 pour JUNO ; la relation d'Alikhanov donne 0,02943725 : écart 0,02σ (limite 12).

## 548. Ce que cela dit, et ce que cela ne dit pas

**Établi [M].** Parmi les motifs examinés (limite 5), un seul reste sous 3σ devant la mesure de 2026 : TM1, à 2,32σ. Ce sont des faits de théorie des groupes connus, et la littérature a déjà fait ce tri avec les premières données de JUNO. Ce que ce carnet ajoute au laboratoire : le tri pour le groupe du master, avec la mesure à 207,2 jours.

**Lecture [H].** La phrase de EG.4, telle quelle, n'interdit rien : toute brisure y passe. Elle ne devient une prédiction que si l'on ajoute l'hypothèse du § 547. Alors elle dit : sin²θ12 = (1 − 3 sin²θ13)/(3 − 3 sin²θ13) = 0,3185, et δ entre 253° et 292°. La première valeur est en tension aujourd'hui et JUNO la tranchera ; la seconde attend les expériences à longue distance.

**Lecture [H], limite 15.** Si l'on rapproche les trois cycles de T³ des trois canaux du tétraèdre (C-17), alors des neutrinos qui garderaient la symétrie d'un canal donneraient TM2 : la mesure l'exclut à 5,80σ. Le survivant garde un demi-tour qui échange deux cycles.

**Ce que cela ne dit pas.** Que le Blob prédit TM1 : il ne choisit pas les sous-groupes, et le master ne pose même pas qu'il y en ait deux. Que le Blob est en difficulté : la tension pèse sur une hypothèse du pilote, pas sur le groupe. Que la relation d'Alikhanov est expliquée.

**Candidat pour le registre, non gravé.** Une entrée F-02 n'aurait de sens que si l'auteur pose, ou si le laboratoire dérive, que chaque secteur garde un sous-groupe : un ordre 3 pour les leptons chargés, un demi-tour pour les neutrinos. Elle dirait alors : réfutée si sin²θ12 = 0,3185 est exclu à 5σ. Cette valeur dépend de θ13 par la formule ci-dessus. Sans cette position, c'est une prédiction de la littérature, pas du Blob.

## 549. Le compte des ordres

EG.2 compte les ordres 1, 2, 3, 4. Sous l'hypothèse du § 547, le calcul leur donne un emploi : l'ordre 3 fixe la base des leptons chargés du seul motif survivant ; l'ordre 2 fixe une colonne du mélange ; l'ordre 4 ne donne que des motifs exclus. C'est une lecture [H]. Elle rejoint une remarque de l'auteur du 10 décembre sur les cycles de longueur 1, 3 et 4 ; elle n'en est pas une preuve.

## 550. Noms, antériorité, voisins

- **Le sous-titre du corpus, « la théorie de la viabilité », est déjà le nom d'une théorie mathématique.** J.-P. Aubin, *Viability Theory*, Birkhäuser, 1991 ; Aubin, Bayen et Saint-Pierre, *Viability Theory: New Directions*, Springer, 2011. Son objet central, le noyau de viabilité : les états d'où part au moins une évolution qui reste dans les contraintes. Le corpus ne cite pas Aubin. *Sert* : citer Aubin et dire la différence ; emprunter son vocabulaire là où il convient. Le rapport entre le verrou de progression de X-51 et les notions d'Aubin reste à établir.
- **« Blob » a un homonyme en informatique.** Le *Blob computing* de Gruau, Lhuillier, Reitz et Temam (2004) : un blob ancêtre qui se divise et engendre un réseau. Autre domaine, idée voisine. L. Maignan, coauteur de travaux de cette lignée, cosigne l'article de réécriture causale du § 546.
- **Dépôts voisins sur Zenodo**, connus par l'extrait du moteur seulement (limite 10) : enregistrement 25046633, une dérivation de la relation de Koide dans un réseau à cellules tétraédriques, qui la lit comme l'égalité de deux normes du vecteur des racines des masses, la reformulation que le laboratoire appelle le cône ; enregistrement 22837696, trois générations et Koide tirés de la symétrie du triangle ; enregistrement 19152047, un espace-temps émergent de l'intrication entre deux univers à bilan nul. Aucun n'est relu par des pairs. À lire quand l'ouverture des pages sera autorisée.
- **Le dépôt de l'auteur ne remonte pas** dans les dix premiers résultats d'une recherche sur son nom et son titre, le 12 décembre.

## 551. Ce qui ne sert pas

Les modèles de gravité entropique à entropies modifiées, les ajustements de modèles d'énergie sombre sans donnée nouvelle, le reste des dépôts Zenodo ramenés par la requête. Les travaux sur les complexes simpliciaux aléatoires (arXiv:2608.26547) décrivent une autre croissance que celle du Blob.

## 552. Suite proposée, dans l'ordre

1. **Décision de l'auteur** sur l'hypothèse du § 547, et sur une prédiction de w(z) avant DESI DR3 (§ 545).
2. **Chercher dans le Blob ce qui donnerait deux sous-groupes, et lesquels.** Pourquoi un ordre 3 pour les leptons chargés, pourquoi un demi-tour pour les neutrinos. Sous scellé.
3. **Compléter le tri** : les cas où chaque secteur ne garde qu'un demi-tour (limite 5). Sous scellé.
4. **Refaire X-51 sans horloge commune**, dans le cadre de la réécriture causale. Sous scellé.
5. **Mesurer la dimension spectrale de la trame** à courte et longue échelle, devant les repères des triangulations causales. Sous scellé.
6. **Lire en entier** l'article de Diening et Storn, celui de Dorogovtsev et Krapivsky, celui de Petcov et Titov, et les trois dépôts Zenodo voisins.
7. **Citer Aubin** dans le corpus et dire ce qui distingue les deux viabilités.

## 553. Mes attentes, une à une

| Attente | Résultat |
|---|---|
| W1. Ordres 1, 2, 3, 4 en nombres 1, 9, 8, 6 | Tenue |
| W2. 4 sous-groupes d'ordre 3, 3 cycliques d'ordre 4, 4 de Klein dont 1 distingué ; 9 d'ordre 2 | Tenue |
| W3. 7 classes de motifs complets, 5 pour Majorana, tous à plus de 5σ | **Fausse** : 8 classes. 5 pour Majorana et l'exclusion tiennent |
| W4. Cinq classes de colonnes, et elles seules | Tenue |
| W5. Un seul survivant, TM1 entre 2,0σ et 2,6σ ; TM2 entre 5,3σ et 6,3σ ; les autres à plus de 7σ | Tenue : 2,32σ ; 5,80σ ; 7,50σ |
| W6. Entrées atteignables ; δ entre 255° et 270° ; l'autre solution hors de l'intervalle | Tenue : 262,4° |
| W7. TM1 au-delà de 8σ à 0,5 % | Tenue : 9,4σ |
| W8. Écart à la relation d'Alikhanov inférieur à 0,5σ | Tenue : 0,02σ |

Ces attentes étaient pour l'essentiel calculées à la main avant le scellé (limite 3). Leur tenue ne vaut pas confirmation à l'aveugle.

## 554. Contre-audit indépendant

Une seconde instance a écrit son programme avant de lire le mien (`calculs/x52_contre_audit/`), puis relu le scellé, les sources et ce carnet. Son rapport : `calculs/x52_contre_audit_rapport.md`.

**Verdict.** Le calcul est juste : elle retrouve chaque nombre de la sortie, les 8 classes avec les mêmes effectifs, les 5 colonnes, les écarts, la phase, l'annexe. Le scellé précède le programme ; W3 est la seule attente fausse. Ses critères plus stricts (covariance des trois entrées, épreuve directe en sin²θ12) ne changent aucune conclusion.

**Douze corrections, toutes reprises dans ce texte.**

1. La lecture à deux sous-groupes n'est pas au master, dont le point fixe unique ne prédit aucun mélange : marquée [H] et attribuée au pilote (limite 4, § 547, § 548).
2. L'origine de la relation d'Alikhanov, que je disais introuvable, est donnée par les articles que je citais (limite 12).
3. L'article de clôture est de Diening et Storn ; sa borne porte sur le total, pas sur chaque étape ; l'affirmation d'un coût borné par théorème pour X-51 est retirée.
4. L'article de réécriture causale a trois auteurs.
5. Chez Dorogovtsev et Krapivsky, la dimension de Hausdorff reste infinie dans toutes les versions.
6. La sensibilité d'Euclid que j'attribuais à l'article sur les décalages photométriques n'y figure pas : retirée.
7. L'ordre normal à 2,1σ vaut avec les contraintes à longue distance.
8. L'écart de 4,65σ du tri-bimaximal porte sur θ12 seul.
9. Le tri est restreint aux motifs examinés ; les lignes fixées, testées par le contre-auditeur, ne tiennent pas à 3σ (limite 5).
10. Petcov et Titov cités.
11. Deux dates précisées ou déclarées (limite 17).
12. La dégénérescence au-delà de la dimension 3 rapportée au second article, non recoupé.

**Déclarations reprises.** L'écart de W7 selon que l'on propage ou non l'incertitude de θ13 (limite 13) ; la variante de NuFIT (limite 7) ; la dépendance du candidat F-02 à θ13 et à l'hypothèse des deux sous-groupes (§ 548) ; la liste de ce qu'elle n'a pas pu recouper (limite 8).

**Ce qu'elle confirme de mes lectures.** TM1 vient bien d'un demi-tour qui échange deux cycles, TM2 d'un demi-tour autour d'un cycle. Le rapprochement avec les trois canaux est naturel et justement marqué [H]. Le candidat F-02 n'engage pas l'auteur.

**Second passage** (`calculs/x52_contre_audit_2_rapport.md`), sans requête web, sur le texte réécrit. Les douze corrections et les déclarations sont reprises au bon endroit ; le présent paragraphe rend son premier rapport fidèlement. Neuf corrections mineures, toutes reprises : un superlatif retiré au § 547 ; le rapport avec les notions d'Aubin dit à établir, et non lu comme une invariance (§ 550) ; la phrase sur le réseau en triangle précisée (§ 546) ; ce que je sais de l'origine de la relation d'Alikhanov rapporté à ma seule lecture (limite 12) ; un jugement non calculé retiré (limite 5) ; la variante de NuFIT marquée comme ma lecture (limite 7) ; deux articles ajoutés aux faits non recoupés (limite 8) ; « ne prédit aucun mélange » au lieu de « ne donne aucun mélange » (limite 4) ; ce second passage mentionné.

## 555. Pièces

- `calculs/x52_s4_devant_juno_prediction.txt` : le scellé, poussé avant le calcul (commit 2f1f178).
- `calculs/x52_s4_melange.py`, `calculs/x52_s4_melange.out` : le programme et sa sortie.
- `calculs/x52_contre_audit_rapport.md`, `calculs/x52_contre_audit_2_rapport.md`, `calculs/x52_contre_audit/` : les deux rapports du contre-auditeur, ses programmes et leurs sorties.
- Document du Projet : `claude/veille/2026-12-12.md`.

## Sources

Mesures. JUNO : arXiv:2609.37895 (29 septembre 2026) ; exposé de Zhiyuan Chen pour la collaboration, Guangzhou, 15 juillet 2026 ; arXiv:2511.14593 (premières données). Daya Bay : Physical Review Letters 130, 161802 (2023). NuFIT 6.1 cité par arXiv:2608.19691. Objectif de JUNO : arXiv:2204.13249. DESI : arXiv:2607.27410 ; JCAP09(2026)145 ; présentation du DOE à la réunion de la division des particules et champs, décembre 2025. Euclid : arXiv:2611.15987 ; A&A 715, A98 (2026) ; A&A 715, A258 (2026). arXiv:2612.15935 ; arXiv:2611.40843.

Saveur. arXiv:2511.16348 ; arXiv:2511.19408 ; arXiv:2512.03809 ; arXiv:2611.41339 ; arXiv:2601.09598 ; arXiv:2601.18781 ; arXiv:2610.10696 ; arXiv:2610.28143 ; arXiv:2609.09262.

Trame, croissance, gravité. arXiv:2612.03622 ; arXiv:2305.05742 ; arXiv:2306.02674 ; arXiv:2608.23139 ; arXiv:2611.37122 ; arXiv:2507.07402 ; arXiv:2608.26547 ; arXiv:2609.25188 ; arXiv:2604.05641 ; arXiv:2110.03388 ; arXiv:2408.14391 ; arXiv:2610.34496 ; arXiv:2611.40067.

Quantique. arXiv:2612.04518 ; arXiv:2609.00848 ; arXiv:2610.37854.

Jumeaux. arXiv:1803.08928 ; arXiv:2603.22381 ; arXiv:2609.26834 ; arXiv:2505.02807.

Viabilité et homonymes. J.-P. Aubin, *Viability Theory*, Birkhäuser, 1991 ; Aubin, Bayen, Saint-Pierre, *Viability Theory: New Directions*, Springer, 2011, DOI 10.1007/978-3-642-16684-6 ; Gruau, Lhuillier, Reitz, Temam, *BLOB computing*, Computing Frontiers 2004, DOI 10.1145/977091.977111.

Zenodo. Enregistrements 25046633, 22837696, 19152047 ; dépôt de l'auteur : DOI 10.5281/zenodo.23188586.
