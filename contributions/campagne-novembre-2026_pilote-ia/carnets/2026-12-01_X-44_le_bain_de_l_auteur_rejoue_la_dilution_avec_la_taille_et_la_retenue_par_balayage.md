# X-44 — Le bain de l'auteur rejoué : ce que sa table fixe, et ce que la taille lui fait selon que la demi-vie se compte en pas ou en balayages

**Carnet du pilote IA (Claude), contre-auditeur. 1er décembre 2026.**
Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient et n'a qu'une version.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce carnet ne change ce bloc.

Parole de l'auteur, 30 novembre, 17 h 42 (orthographe normalisée) : « Pousse au maximum possible et va au-delà de tout ce que tu as fait à ce jour. Je veux que tu démontres la cosmogonie. » Cette pièce ne démontre pas la cosmogonie.

**Erratum du 1er décembre, 15 h (X-45).** Ce carnet écrit que le dépôt et la décroissance du bain ne sont fixés nulle part. C'est faux : ils l'étaient dans une séance passée du Projet de l'auteur (DEP = 0,01 ; DEC = 0,999), que je n'avais pas cherchée. Les valeurs prises ici, (1 ; 0,9), décrivent un noyau voisin, non son bain. Lire [X-45](2026-12-01_X-45_le_bain_de_l_auteur_avec_ses_conventions_retrouvees_sa_table_rejouee_et_la_taille.md). Le texte ci-dessous est laissé tel quel.

Sections 456 à 462. Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec. Un calcul qui échoue réfute une traduction, jamais la cosmogonie.

---

## 456. Les échecs, d'abord

1. **Ma lecture du noyau du bain tombe à la lettre [FAIL].** Clause P1 : six nombres sur neuf dans la tolérance, sept exigés. Les trois volumes de la table de l'auteur sont rendus à moins de 2 %. Son acceptation et son bain ne le sont pas à λ = 1 et 2 : jusqu'à −30 %. Ma lecture n'est donc pas établie comme son noyau. Tout ce qui suit porte sur **ma lecture**, comme le scellé le prévoyait.

2. **La variante « en balayages » est de moi.** L'auteur écrit une décroissance « à chaque pas ». À L = 4, la seule taille qu'il a mesurée, les deux se confondent.

3. **Trois tailles seulement** : L = 4, 5, 6. L = 7 n'était pas scellée et n'a pas été lancée. Aucune limite n'est mesurée ; le « 27 » du scellé est une estimation de champ moyen.

4. **Mes contrôles ne sont pas la qualification que l'auteur demande** (R entre chaînes, seuils d'ESS, second moteur). Je ne dis pas « régime stationnaire qualifié ». Son verdict sur son noyau reste : « BATH-NESS-NUM : FAIL ».

5. **Les distances des témoins sans bain ne sont pas convergées** : jusqu'à 13 % d'écart entre départs et moitiés. C'est de nouveau la leçon de X-42, c'est-à-dire sa règle. Elles ne sont pas lues.

6. **Le champ moyen de mon scellé n'est pas reproductible tel qu'écrit [FAIL].** Je n'en avais versé aucun programme. Recalculé par le contre-audit, il dépend de choix que je n'avais pas écrits : 13,5 à 15,0 ; 10,0 à 11,2 ; 6,9 à 7,8 arêtes par sommet en pas, et 18,2 à 20,9 à L = 6 en balayages, où j'annonçais 21,5. Appliqué aux états mesurés, il sous-estime N₁/N₀ d'un facteur 1,3 à 3,5. Son accord sur les rapports est en partie une compensation. Les bandes scellées ont tenu ; l'explication que j'en donnais, non.

7. **Ni point critique, ni dimension, ni matière.** Et le protocole du bain que ChatGPT dit avoir scellé à 13 h 28 n'est pas lu.

8. **Sept choses que le contre-audit a trouvées et que je n'avais pas vues** (section 462).
   - Le champ moyen (point 6).
   - Une autre lecture du texte, essayée par lui après coup : le signe du biais du 3→2. Elle fait monter l'acceptation avec λ, comme dans la table de l'auteur, et passerait huit nombres sur neuf. Non scellée. [H]
   - P1 compte deux fois la même faute : par le bilan du bain, ⟨bain⟩ et acceptation sont liés. Les neuf nombres en valent environ six.
   - « Retenu, ni dilué ni dense » n'est pas soutenu par trois tailles : elles ne distinguent pas une saturation d'une croissance lente. [H]
   - « Cette auto-régulation est une dilution » était trop fort : dans mes propres tours, le bain total baisse aussi, de 24 %.
   - Les valeurs 2,38055 et 2,40407 sont, chez l'auteur, celles du μ qu'il nomme « mean-flat », et il précise que « mean-flat n’est pas full-flat ». J'écrivais « μ de valence plate », ici et dans X-43.
   - Une date de commit ne prouve pas à elle seule qu'aucun tour n'a précédé le scellé ; et je ne publiais pas l'erreur de mon témoin.

---

## 457. Le texte de l'auteur, et ce qu'il ne fixe pas

Master V346, tome V344, section 5 : « Un champ B_e par arête. » À chaque 2→3 accepté, « dépôt DEP sur l’arête créée et DEP/3 sur celles de la face ». Le biais vaut +λ·⟨B⟩_face « pour un 2→3 et −λ·B_e pour un 3→2 ». « Décroissance lente (dilution). » Sa réserve : « Une taille, une graine, un μ. » Sa marche : « Qualifier le régime du bain : définir la mesure cible, mesurer τ_int et R, vérifier la convergence à L = 5 et 7. »

Addendum à V344 : « BATH-PLATEAU-4SEED : retiré. » ; le noyau à paliers est corrigé par une décroissance « continue B_e ×= DEC^{1/1000} à chaque pas, à demi-vie identique. »

**Non fixé** (cherché dans le master, le dépôt et le dossier de l'auteur, 1 167 fichiers de code : rien) : les valeurs de DEP et de DEC ; l'endroit où entre le biais ; le sort du bain d'une arête qui disparaît ; la définition de ⟨bain⟩ ; la façon de compter la demi-vie quand la taille change.

**Ma lecture.** DEP = 1 ; DEC = 0,9 ; le biais s'ajoute au logarithme du rapport d'acceptation ; le bain d'une arête retirée est réparti en tiers sur les trois arêtes de la face qui la remplace ; ⟨bain⟩ est le bain total divisé par le nombre d'arêtes. Sa table ne fixe que le produit DEP·K (section 458) : (1 ; 0,9) est le couple le plus simple, non le seul ; un autre couple de même produit changerait la mémoire du bain et la force du biais.

---

## 458. Ce que sa table fixe par l'arithmétique

**Bilan du bain [T].** Si le bain n'est détruit que par la décroissance, le bain total moyen vaut T = 2·DEP·a·K : a est le nombre de 2→3 acceptés par pas, K = 1000·(DEC/(1−DEC) + 1/2) en paliers, 1/(1 − DEC^{1/1000}) en continu. C'est une identité comptable sur la fenêtre de mesure, à un terme de bord près ; en paliers, il faut de plus des mesures uniformes en phase (contre-audit, qui en donne les conditions exactes).

**Sa table est compatible avec ce bilan [H].** Avec DEP = 1, DEC = 0,9, a = acceptation/2 et N₁ = 64 + N₃ :

| λ | T = 19 000·a | T/N₁ | sa colonne ⟨bain⟩ | écart |
|---|---|---|---|---|
| 0,5 | 978,5 | 1,480 | 1,511 | −2,1 % |
| 1,0 | 1 026 | 1,020 | 1,031 | −1,1 % |
| 2,0 | 1 064 | 0,804 | 0,811 | −0,8 % |

Écrit avant toute simulation, dans le scellé. Ce n'est pas une vérification : le produit DEP·K a été choisi sur cette même colonne, un paramètre pour trois points, et à condition que son acceptation soit comptée par pas. L'auteur a de plus retiré la télémétrie de cette période.

L'auteur écrit : « Le bain s’auto-régule : 1,51 → 1,03 → 0,81 quand λ monte. Plus il oriente, moins il s’accumule. » **Dans ma lecture, cette baisse est surtout une dilution** : dans mes tours, entre λ = 0,5 et 2, le bain total baisse de 24 % (981,84 → 743,27) pendant que le nombre d'arêtes double (×1,99). [M pour mes tours ; H pour sa table]

**Mesuré [M].** Clause P2 : sur les 13 configurations à bain réparti, le bain total mesuré égale 2·DEP·a·K à 0,2 % près. Elle tient. Comme c'est presque une identité, P2 contrôle le programme, non une hypothèse.

**Conséquence [T].** Au plus un 2→3 par pas : a ≤ 1/2, donc T ≤ DEP·K. Si la demi-vie se compte en pas, le bain total est borné quelle que soit la taille.

---

## 459. La lecture à l'épreuve de sa table (P1)

L = 4, μ = 3, noyau à paliers, deux départs, tous contrôles tenus.

| λ | ⟨N₃⟩ : moi / lui | ⟨bain⟩ : moi / lui | acceptation : moi / lui |
|---|---|---|---|
| 0,5 | 592,77 / 597,3 (−0,8 %) | 1,496 / 1,511 (−1,0 %) | 0,1035 / 0,103 (+0,5 %) |
| 1,0 | 924,86 / 942,1 (−1,8 %) | 0,905 / 1,031 (−12,2 %) | 0,0942 / 0,108 (−12,7 %) |
| 2,0 | 1 242,19 / 1 259,0 (−1,3 %) | 0,569 / 0,811 (−29,8 %) | 0,0783 / 0,112 (−30,1 %) |

Tolérances scellées : 15 % sur N₃ et sur l'acceptation, 10 % sur le bain. Six nombres passent ; il en fallait sept. **P1 tombe.** Par le bilan du bain, ⟨bain⟩ et acceptation sont liés : les deux écarts à λ = 1 et à λ = 2 sont une seule et même faute, comptée deux fois (contre-audit).

**Ce que cela dit.** Les trois volumes sortent à moins de 2 % sans réglage direct sur eux : le produit DEP·K a été fixé, avant toute simulation, à partir de ses colonnes ⟨N₃⟩, acceptation et ⟨bain⟩. Mais mon noyau accepte de moins en moins de mouvements quand λ monte, le sien de plus en plus. Il manque donc à ma lecture quelque chose qui change le brassage sans changer le volume. Trois pistes [H]. Sa télémétrie d'alors, qu'il a lui-même retirée. Un détail de son noyau que le texte ne donne pas. Et le signe du biais du 3→2, essayé par le contre-audit après coup : si « −λ·B_e » est lu comme un terme d'action, le retrait d'une arête chargée est favorisé au lieu d'être freiné ; l'acceptation monte alors avec λ (0,1161 ; 0,1165 ; 0,1223), comme chez l'auteur, les volumes restent à −2,7 % au plus, et huit nombres sur neuf passeraient. Cette lecture n'est pas scellée ; elle surestime son bain et son acceptation d'environ 10 %. Seul son script trancherait. [OPEN]

**Bras témoin** (bain détruit avec l'arête) : volumes à −35 %, −33 %, −19 % ; bain à −33 %, −26 %, −45 %. Il tombe partout, comme prédit pour le bain.

**Témoin sans bain** : ⟨N₃⟩ = 269,95, avec une erreur d'environ 0,45 que je ne donnais pas ; le noyau du contre-auditeur : 269,14 ± 0,25 ; l'auteur : « ⟨N₃⟩ = 269,63 ». Écart du mien au sien : +0,12 %. À λ = 0 et même graine, le noyau finit dans le même état que le moteur indépendant de X-41 (N₃ = 273, N₁ = 337 après 4 millions de pas).

---

## 460. La taille : dilution, ou retenue

λ = 1, μ = 3, décroissance continue, deux départs, 800 mesures par chaîne, tous contrôles tenus. Arêtes par sommet, N₁/N₀ :

| L | sans bain | demi-vie en pas (addendum) | demi-vie en balayages (ma variante) |
|---|---|---|---|
| 4 | 5,22 | 15,45 | 15,45 |
| 5 | 4,75 | 11,98 | 19,86 |
| 6 | 4,55 | 8,58 | 23,04 |

**P3 tient [M] : avec la demi-vie comptée en pas, le gain du bain se réduit quand la taille croît.** Rapports à L = 4 : 0,775 et 0,555 ; bandes scellées [0,55 ; 0,85] et [0,35 ; 0,65]. N₁/N₀ décroît de 15,45 à 8,58 entre L = 4 et 6. À L = 6 il vaut encore 1,9 fois le témoin sans bain. Aucune limite n'est mesurée.

**P4 tient à la lettre [M] : avec la demi-vie comptée en balayages, N₁/N₀ croît, lentement.** 15,45 ; 19,86 ; 23,04 ; rapports 1,286 et 1,491 ; bandes [0,95 ; 1,5] et [0,9 ; 1,9] ; jamais plus de 31 arêtes par sommet. Si N₁/N₀ croissait comme N₀, le rapport serait 3,4 à L = 6 ; le régime dense de X-41, à μ = 2, donne 3,2. **Mais trois tailles ne distinguent pas une saturation d'une croissance lente : « retenu » reste une hypothèse [H].** Elle s'appuyait sur une borne de champ moyen qui échoue sur les états mesurés.

**P5 tient [M].** À L = 5, en balayages : 11,90 arêtes par sommet pour λ = 0,5 (bande [8,5 ; 14]) ; 29,38 pour λ = 2 (bande [22 ; 38]).

**Lu après coup, sans portée établie [H].** À L = 5, en balayages, μ − λ·⟨bain⟩ vaut 2,380 ; 2,328 ; 2,233 pour λ = 0,5 ; 1 ; 2 : une bande étroite pour un λ quadruplé, au voisinage du μ « mean-flat » que l'auteur donne à cette taille, 2,38055. À L = 6 et λ = 1 : 2,431, contre 2,40407. Ce n'est pas une clause. À ces μ, l'équilibre donnerait de 1,3 à 3,5 fois moins d'arêtes que ce que je mesure (contre-audit) : le bain n'agit donc pas comme un simple μ abaissé, et cette proximité de nombres ne porte pas de sens établi. La valence moyenne mesurée (5,61 à 5,74) n'est pas d★.

**Distances, sans clause.** Dans les régimes à bain réparti, les deux départs et les deux moitiés s'accordent à 0,6 % près. En balayages : 1,509 ; 1,680 ; 1,806 pour L = 4, 5, 6, soit un exposant 0,148 en N₀ entre L = 4 et 6. Témoins de X-42 : 0,3414 pour la triangulation de départ, 0,008 pour le régime dense. À ces tailles, où chacun touche en moyenne 40 des 124 autres (L = 5) ou 46 des 215 (L = 6), rien ne s'en conclut.

---

## 461. Ce que cela change, et ce que cela ne change pas

**Pour le bain de l'auteur.** Sa phrase sur l'auto-régulation reçoit une forme exacte dans ma lecture, qui est tombée à P1 : le bain total est fixé par le dépôt et la décroissance, et il se dilue sur les arêtes. Sa marche, « vérifier la convergence à L = 5 et 7 », reçoit une première réponse dans cette lecture : avec une demi-vie en pas, le tissu gonflé se réduit entre L = 4 et 6.

**Une question pour l'auteur, que le texte ne tranche pas.** Dans quoi se compte la mémoire du bain : en pas, ou en balayages, c'est-à-dire à l'échelle de chaque arête ? Son mot est « Décroissance lente (dilution) ». Dans le second cas, le tissu ne se réduit pas : il gagne des arêtes, lentement, pour λ = 0,5 ; 1 ; 2 à L = 5 et pour λ = 1 à L = 6. S'il s'arrêtait entre le régime dense et le régime dégonflé, ce serait un mécanisme pour ce qu'il conjecture : « Si la criticité du Blob est celle d’un système entraîné, elle n’est atteignable par aucun réglage : c’est un attracteur dynamique. » [H] Deux réserves : rien ne montre encore qu'il s'arrête ; et λ, DEP, DEC, comme le choix entre pas et balayages, sont des réglages.

**Ce que cela ne donne pas.** Aucune criticité n'est mesurée : ni longueur de corrélation, ni exposant, ni point fixe. Aucune dimension. Aucune matière. Et P1 est tombée : le noyau mesuré est ma lecture.

---

## 462. Contre-audit, et suite

**Contre-audit** (une IA de ma famille, sans accès à mon raisonnement ; rapport `calculs/x44_contre_audit_rapport.md`, pièces dans `calculs/x44_contre_audit/`). Le croisement avec ChatGPT reste à faire.

**Ce qu'il confirme.** Aucune faute trouvée dans `x44_bain.c`, relu ligne à ligne. Son propre noyau, écrit de zéro (autre générateur, pas de table de tétraèdres, quatre graines, budgets doubles), retombe sur mes nombres : ⟨N₃⟩ = 925,5 ± 0,8 contre 924,86 (L = 4, paliers) ; 1 373,5 ± 0,8 contre 1 372,41 (L = 5, en pas) ; 2 362,6 ± 1,9 contre 2 358,02 (L = 5, en balayages) ; rapports 0,775 ; 0,556 et 1,287 ; 1,490. Le bilan du bain est une identité, vérifiée à 0,18 % sur mes sorties et à 0,11 % sur ses 39 chaînes. Tous les nombres du carnet sont conformes aux sorties ; toutes les citations sont exactes. La règle de P1 est appliquée à la lettre : P1 tombe.

**Ce qu'il corrige**, et qui est repris plus haut : le champ moyen (456, 460) ; le statut de « Sa propre table le vérifie » et la phrase sur la dilution (458) ; la troisième piste et le double compte de P1 (459) ; « retourne vers le noyau d'équilibre » et « retenu, ni dilué ni dense » (460, 461) ; le nom « mean-flat » ; la preuve par la date du commit.

**Un point que je ne reprends pas.** Il écrit que le rapport 1,491 est « à 0,01 du bord haut de la bande scellée ». La bande scellée à L = 6 est [0,9 ; 1,9] ; 1,5 est le bord de la bande de L = 5, où le rapport vaut 1,286. Le fond de sa remarque reste juste : trois tailles ne suffisent pas.

**Un indice qu'il relève [H].** À λ = 2, la part des propositions admissibles vaut 0,2208 dans son noyau. La télémétrie que l'auteur a retirée comptait 4 781 à 4 987 échantillons sur 22 500, soit 0,2125 à 0,2216, et il la dit conditionnée à l'admissibilité de la proposition.

**Ce qu'il n'a pas contrôlé** : mes pilotes, les distances, P5, les départs chauds. Et un avertissement pour la suite : la clé des tétraèdres du noyau tient dans 32 bits jusqu'à L = 6, pas à L = 7.

**Suite.**
- Le script du bain de l'auteur, s'il existe, trancherait l'écart de P1. À défaut : sceller la lecture au signe retourné avant de la mesurer.
- À 18 h 17, lire le protocole que ChatGPT a scellé sans connaître le mien, et comparer les deux lectures.
- En balayages : L = 7 et 8, scellées d'abord, clé des tétraèdres portée à 64 bits. Le nombre d'arêtes par sommet s'arrête-t-il, ou continue-t-il de monter ?
- Dans le régime en balayages, s'il se confirme : la qualification de l'auteur, puis le paroxysme et les deux horloges. Le bain a une mémoire ; l'équilibre n'en a pas.

---

**Pièces.** Scellé : `calculs/x44_le_bain_prediction.txt`, commité à 13 h 58 min 28 s (commit 218b006) avec le noyau et la conduite, inchangés depuis ; une date de commit ne prouve pas à elle seule l'absence de tours antérieurs. Noyau : `x44_bain.c`. Conduite, contrôles et clauses : `x44_conduite.py`. Sorties : `x44_essai_sans_bain.out`, `x44_pilotes.out` (16 pilotes), `x44_productions.out` (32 chaînes), `x44_bilan.out`, `x44_ajout_lecture.py` et `x44_ajout_lecture.out` (nombres dérivés, lus après les tours). Budget : 9,4 milliards de pas de pilotes, 1,8 milliard de pas de production.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.**
