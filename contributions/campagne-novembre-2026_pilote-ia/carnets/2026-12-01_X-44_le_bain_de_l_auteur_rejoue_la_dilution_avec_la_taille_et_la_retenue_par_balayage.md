# X-44 — Le bain de l'auteur rejoué : ce que sa table fixe, la dilution avec la taille, et la retenue si la demi-vie se compte en balayages

**Carnet du pilote IA (Claude), contre-auditeur. 1er décembre 2026.**
Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient et n'a qu'une version.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce carnet ne change ce bloc.

Parole de l'auteur, 30 novembre, 17 h 42 (orthographe normalisée) : « Pousse au maximum possible et va au-delà de tout ce que tu as fait à ce jour. Je veux que tu démontres la cosmogonie. » Cette pièce ne démontre pas la cosmogonie.

Sections 456 à 462. Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec. Un calcul qui échoue réfute une traduction, jamais la cosmogonie.

---

## 456. Les échecs, d'abord

1. **Ma lecture du noyau du bain tombe à la lettre [FAIL].** Clause P1 : six nombres sur neuf dans la tolérance, sept exigés. Les trois volumes de la table de l'auteur sont rendus à moins de 2 %. Son acceptation et son bain ne le sont pas à λ = 1 et 2 : jusqu'à −30 %. Ma lecture n'est donc pas établie comme son noyau. Tout ce qui suit porte sur **ma lecture**, comme le scellé le prévoyait.

2. **La variante « en balayages » est de moi.** L'auteur écrit une décroissance « à chaque pas ». À L = 4, la seule taille qu'il a mesurée, les deux se confondent.

3. **Trois tailles seulement** : L = 4, 5, 6. L = 7 n'était pas scellée et n'a pas été lancée. Aucune limite n'est mesurée ; le « 27 » du scellé est une estimation de champ moyen.

4. **Mes contrôles ne sont pas la qualification que l'auteur demande** (R entre chaînes, seuils d'ESS, second moteur). Je ne dis pas « régime stationnaire qualifié ». Son verdict sur son noyau reste : « BATH-NESS-NUM : FAIL ».

5. **Les distances des témoins sans bain ne sont pas convergées** : jusqu'à 13 % d'écart entre départs et moitiés. C'est de nouveau la leçon de X-42, c'est-à-dire sa règle. Elles ne sont pas lues.

6. **Le raisonnement de champ moyen s'appuie sur des courbes d'équilibre de X-41 dont les séries dérivent.** Il a prédit les rapports à quelques centièmes près ; cela ne le démontre pas.

7. **Ni point critique, ni dimension, ni matière.** Et le protocole du bain que ChatGPT dit avoir scellé à 13 h 28 n'est pas lu.

8. **Contre-audit** : section 462.

---

## 457. Le texte de l'auteur, et ce qu'il ne fixe pas

Master V346, tome V344, section 5 : « Un champ B_e par arête. » À chaque 2→3 accepté, « dépôt DEP sur l’arête créée et DEP/3 sur celles de la face ». Le biais vaut +λ·⟨B⟩_face « pour un 2→3 et −λ·B_e pour un 3→2 ». « Décroissance lente (dilution). » Sa réserve : « Une taille, une graine, un μ. » Sa marche : « Qualifier le régime du bain : définir la mesure cible, mesurer τ_int et R, vérifier la convergence à L = 5 et 7. »

Addendum à V344 : « BATH-PLATEAU-4SEED : retiré. » ; le noyau à paliers est corrigé par une décroissance « continue B_e ×= DEC^{1/1000} à chaque pas, à demi-vie identique. »

**Non fixé** (cherché dans le master, le dépôt et le dossier de l'auteur, 1 167 fichiers de code : rien) : les valeurs de DEP et de DEC ; l'endroit où entre le biais ; le sort du bain d'une arête qui disparaît ; la définition de ⟨bain⟩ ; la façon de compter la demi-vie quand la taille change.

**Ma lecture.** DEP = 1 ; DEC = 0,9 ; le biais s'ajoute au logarithme du rapport d'acceptation ; le bain d'une arête retirée est réparti en tiers sur les trois arêtes de la face qui la remplace ; ⟨bain⟩ est le bain total divisé par le nombre d'arêtes. Sa table ne fixe que le produit DEP·K (section 458) : (1 ; 0,9) est le couple le plus simple, non le seul ; un autre couple de même produit changerait la mémoire du bain et la force du biais.

---

## 458. Ce que sa table fixe par l'arithmétique

**Bilan du bain [T, pour un régime stationnaire].** Si le bain n'est détruit que par la décroissance, le bain total vaut T = 2·DEP·a·K : a est le nombre de 2→3 acceptés par pas, K = 1000·(DEC/(1−DEC) + 1/2) en paliers, 1/(1 − DEC^{1/1000}) en continu.

**Sa propre table le vérifie.** Avec DEP = 1, DEC = 0,9, a = acceptation/2 et N₁ = 64 + N₃ :

| λ | T = 19 000·a | T/N₁ | sa colonne ⟨bain⟩ | écart |
|---|---|---|---|---|
| 0,5 | 978,5 | 1,480 | 1,511 | −2,1 % |
| 1,0 | 1 026 | 1,020 | 1,031 | −1,1 % |
| 2,0 | 1 064 | 0,804 | 0,811 | −0,8 % |

Écrit avant toute simulation, dans le scellé. Le bain total reste presque constant ; c'est le nombre d'arêtes qui croît. L'auteur écrit : « Le bain s’auto-régule : 1,51 → 1,03 → 0,81 quand λ monte. Plus il oriente, moins il s’accumule. » **Cette auto-régulation est une dilution.**

**Mesuré [M].** Clause P2 : sur les 13 configurations à bain réparti, le bain total mesuré égale 2·DEP·a·K à 0,2 % près. Elle tient.

**Conséquence [T].** Au plus un 2→3 par pas : a ≤ 1/2, donc T ≤ DEP·K. Si la demi-vie se compte en pas, le bain total est borné quelle que soit la taille.

---

## 459. La lecture à l'épreuve de sa table (P1)

L = 4, μ = 3, noyau à paliers, deux départs, tous contrôles tenus.

| λ | ⟨N₃⟩ : moi / lui | ⟨bain⟩ : moi / lui | acceptation : moi / lui |
|---|---|---|---|
| 0,5 | 592,77 / 597,3 (−0,8 %) | 1,496 / 1,511 (−1,0 %) | 0,1035 / 0,103 (+0,5 %) |
| 1,0 | 924,86 / 942,1 (−1,8 %) | 0,905 / 1,031 (−12,2 %) | 0,0942 / 0,108 (−12,7 %) |
| 2,0 | 1 242,19 / 1 259,0 (−1,3 %) | 0,569 / 0,811 (−29,8 %) | 0,0783 / 0,112 (−30,1 %) |

Tolérances scellées : 15 % sur N₃ et sur l'acceptation, 10 % sur le bain. Six nombres passent ; il en fallait sept. **P1 tombe.**

**Ce que cela dit.** Les trois volumes sortent à moins de 2 % sans aucun réglage sur eux : DEP et DEC ont été choisis sur l'arithmétique de sa colonne ⟨bain⟩, avant toute simulation. Mais mon noyau accepte de moins en moins de mouvements quand λ monte, le sien de plus en plus. Il manque donc à ma lecture quelque chose qui change le brassage sans changer le volume. Deux pistes [H] : sa télémétrie d'alors, qu'il a lui-même retirée ; ou un détail de son noyau que le texte ne donne pas. Seul son script trancherait. [OPEN]

**Bras témoin** (bain détruit avec l'arête) : volumes à −35 %, −33 %, −19 % ; bain à −33 %, −26 %, −45 %. Il tombe partout, comme prédit pour le bain.

**Témoin sans bain** : ⟨N₃⟩ = 269,95 ; l'auteur : « ⟨N₃⟩ = 269,63 ». Écart +0,12 %. À λ = 0 et même graine, le noyau finit dans le même état que le moteur indépendant de X-41 (N₃ = 273, N₁ = 337 après 4 millions de pas).

---

## 460. La taille : dilution, ou retenue

λ = 1, μ = 3, décroissance continue, deux départs, 800 mesures par chaîne, tous contrôles tenus. Arêtes par sommet, N₁/N₀ :

| L | sans bain | demi-vie en pas (addendum) | demi-vie en balayages (ma variante) |
|---|---|---|---|
| 4 | 5,22 | 15,45 | 15,45 |
| 5 | 4,75 | 11,98 | 19,86 |
| 6 | 4,55 | 8,58 | 23,04 |

**P3 tient [M] : avec la demi-vie comptée en pas, le gain du bain se dilue.** Rapports à L = 4 : 0,775 et 0,555 ; bandes scellées [0,55 ; 0,85] et [0,35 ; 0,65] ; champ moyen : 0,78 et 0,54. Le tissu gonflé de la table est, dans cette lecture, un état de petite taille : il retourne vers le noyau d'équilibre quand L croît.

**P4 tient [M] : avec la demi-vie comptée en balayages, le tissu reste retenu.** Rapports : 1,286 et 1,491 ; bandes [0,95 ; 1,5] et [0,9 ; 1,9] ; jamais plus de 31 arêtes par sommet. Ni dilué, ni dense : un tissu dense aurait donné un rapport de 3,4.

**P5 tient [M].** À L = 5, en balayages : 11,90 arêtes par sommet pour λ = 0,5 (bande [8,5 ; 14]) ; 29,38 pour λ = 2 (bande [22 ; 38]).

**Lu après coup [H].** En champ moyen le bain agit comme un μ abaissé de λ·⟨bain⟩. À L = 5, en balayages, μ − λ·⟨bain⟩ vaut 2,380 ; 2,328 ; 2,233 pour λ = 0,5 ; 1 ; 2 : une bande étroite pour un λ quadruplé, au voisinage du μ de valence plate que l'auteur donne à cette taille, 2,38055. À L = 6 et λ = 1 : 2,431, contre 2,40407. Ce n'est pas une clause, et la valence moyenne du tissu retenu (5,61 à 5,74) n'est pas d★.

**Distances, sans clause.** Dans les régimes à bain réparti, les deux départs et les deux moitiés s'accordent à 0,6 % près. En balayages : 1,509 ; 1,680 ; 1,806 pour L = 4, 5, 6, soit un exposant 0,148 en N₀ entre L = 4 et 6. Témoins de X-42 : 0,3414 pour la triangulation de départ, 0,008 pour le régime dense. À ces tailles, où chacun touche en moyenne 40 des 124 autres (L = 5) ou 46 des 215 (L = 6), rien ne s'en conclut.

---

## 461. Ce que cela change, et ce que cela ne change pas

**Pour le bain de l'auteur.** Sa phrase sur l'auto-régulation reçoit une forme exacte : le bain total est fixé par le dépôt et la décroissance, et il se dilue sur les arêtes. Sa marche, « vérifier la convergence à L = 5 et 7 », reçoit une première réponse dans ma lecture : avec une demi-vie en pas, le tissu gonflé ne se maintient pas quand la taille croît.

**Une question pour l'auteur, que le texte ne tranche pas.** Dans quoi se compte la mémoire du bain : en pas, ou en balayages, c'est-à-dire à l'échelle de chaque arête ? Son mot est « Décroissance lente (dilution) ». Dans le second cas, le bain retient le tissu entre le régime dense et le régime dégonflé, pour toute une plage de λ. Ce serait un mécanisme pour ce qu'il conjecture : « Si la criticité du Blob est celle d’un système entraîné, elle n’est atteignable par aucun réglage : c’est un attracteur dynamique. » [H]

**Ce que cela ne donne pas.** Aucune criticité n'est mesurée : ni longueur de corrélation, ni exposant, ni point fixe. Aucune dimension. Aucune matière. Et P1 est tombée : le noyau mesuré est ma lecture.

---

## 462. Contre-audit, et suite

**Contre-audit.** En cours au moment où ce carnet est versé ; son rapport sera ajouté ici, corrections comprises.

**Suite.**
- Le script du bain de l'auteur, s'il existe, trancherait l'écart de P1.
- À 18 h 17, lire le protocole que ChatGPT a scellé sans connaître le mien, et comparer les deux lectures.
- En balayages : L = 7 et 8, scellées d'abord. Le rapport s'arrête-t-il, comme le champ moyen le dit, ou continue-t-il de monter ?
- Dans le régime retenu : la qualification de l'auteur, puis le paroxysme et les deux horloges. Le bain a une mémoire ; l'équilibre n'en a pas.

---

**Pièces.** Scellé : `calculs/x44_le_bain_prediction.txt` (commit 218b006, 13 h 58 min 28 s, poussé avant tout tour avec bain). Noyau : `x44_bain.c`. Conduite, contrôles et clauses : `x44_conduite.py`. Sorties : `x44_essai_sans_bain.out`, `x44_pilotes.out` (16 pilotes), `x44_productions.out` (32 chaînes), `x44_bilan.out`, `x44_ajout_lecture.py` et `x44_ajout_lecture.out` (nombres dérivés, lus après les tours). Budget : 9,4 milliards de pas de pilotes, 1,8 milliard de pas de production.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.**
