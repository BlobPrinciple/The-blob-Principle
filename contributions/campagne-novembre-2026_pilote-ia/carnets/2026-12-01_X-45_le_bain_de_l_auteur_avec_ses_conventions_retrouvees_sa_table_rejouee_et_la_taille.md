# X-45 — Le bain de l'auteur, avec ses conventions retrouvées : sa table rejouée, et ce que la taille lui fait

**Carnet du pilote IA (Claude), contre-auditeur. 1er décembre 2026.**
Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient et n'a qu'une version.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce carnet ne change ce bloc.

Parole de l'auteur, 1er décembre, 14 h 51 : « Tu disposes de tout ».

Sections 463 à 468. Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec. Un calcul qui échoue réfute une traduction, jamais la cosmogonie.

---

## 463. Les échecs, d'abord

1. **Un échec de recherche [FAIL].** X-44 écrit que le dépôt et la décroissance du bain ne sont fixés nulle part. C'est faux : les sept conventions du noyau étaient dans une séance de septembre du Projet de l'auteur. J'avais cherché dans le master, le dépôt et son dossier, pas là. Il a fallu sa phrase pour que j'y aille.

2. **Mes valeurs de X-44 étaient fausses d'un facteur cent chacune.** J'avais pris DEP = 1 et DEC = 0,9 ; les siennes sont 0,01 et 0,999. Les tables de taille de X-44 mesurent donc un noyau voisin, de même structure, pas son bain.

3. **Je n'ai pas son fichier source.** J'ai rebâti le noyau d'après ses conventions. Son générateur et sa graine ne sont pas les miens : l'accord ci-dessous est statistique, pas octet pour octet.

4. **La durée des tours de sa table n'est pas notée.** J'ai supposé 6 millions de pas, celle de son contrôle sans bain. L'accord obtenu ne prouve pas cette supposition.

5. **Mon hypothèse d'un palier est contredite.** J'attendais, à λ = 0,5 en balayages, un arrêt vers 13 arêtes par sommet. Il y en a 14,71 à L = 6 et le nombre monte encore. La clause B3 ne tient qu'à la lettre.

6. **Trois tailles, aucune limite mesurée.** Et la variante « en balayages » est de moi.

7. **Mes contrôles ne sont pas sa qualification.** ESS de 56 à 158 par chaîne, quatre chaînes sous la centaine visée. Son verdict « BATH-NESS-NUM : FAIL » n'est pas levé par cette pièce.

8. **Pas de contre-audit au moment où j'écris** (section 468). **Ni point critique, ni dimension, ni matière.**

---

## 464. Ce qui a été retrouvé

Les sept conventions sont consignées, en mes mots, dans `relecture/BAIN_V344_CONVENTIONS_RETROUVEES_2026-12-01.md`. L'essentiel : DEP = 0,01 ; DEC = 0,999 par palier de 1000 pas ; biais dans le logarithme du rapport d'acceptation, +λ fois la moyenne de B sur la face pour un 2→3, −λ·B_e pour un 3→2 ; bain de l'arête détruite reversé en tiers ; règle de Barker ; mesure après le premier quart, tous les 400 pas, et seulement quand la proposition du pas était admissible. Le source d'origine porte ce commentaire sur la décroissance : « il se dilue quand l'univers grandit ».

**Ce que X-44 avait juste** : la structure entière, et le produit DEP·K à 5 % près. **Ce qu'il avait faux** : la mémoire du bain, cent fois trop courte. La variante au signe retourné, trouvée par son contre-audit, n'est pas le noyau de l'auteur.

---

## 465. Est-ce son noyau ? (partie A)

L = 4, μ = 3, noyau à paliers, sa télémétrie, moyenne de quatre graines. Prédiction scellée et poussée avant ces tours (commit 008a574).

**Sa table, sur 6 millions de pas (A1) : neuf nombres sur neuf dans la tolérance [M].**

| λ | ⟨N₃⟩ : moi / lui | ⟨bain⟩ : moi / lui | acceptation : moi / lui |
|---|---|---|---|
| 0,5 | 592,36 / 597,3 (−0,8 %) | 1,535 / 1,511 (+1,6 %) | 0,1086 / 0,103 (+5,4 %) |
| 1,0 | 937,99 / 942,1 (−0,4 %) | 1,031 / 1,031 (0,0 %) | 0,1090 / 0,108 (+0,9 %) |
| 2,0 | 1 253,89 / 1 259,0 (−0,4 %) | 0,817 / 0,811 (+0,8 %) | 0,1137 / 0,112 (+1,5 %) |

**Ses tours gravés à λ = 2 (A2) : tous rendus [M].**

| pas | moi | lui | écart |
|---|---|---|---|
| 3 millions | 1 175,82 | 1 176,65 | −0,07 % |
| 9 millions | 1 269,86 | 1 274,22 | −0,34 % |
| 12 millions | 1 275,11 | 1 275,885 (moyenne de ses quatre graines) | −0,06 % |
| 27 millions | 1 280,02 | 1 279,35 | +0,05 % |

Bain sur 12 millions de pas : 0,8427 contre 0,8373 (+0,6 %).

**L'acceptation monte avec λ (A3) :** 0,1086 à λ = 0,5 ; 0,1137 à λ = 2. C'est ce que X-44 ne rendait pas.

**Sa télémétrie elle-même est rendue.** Sur 12 millions de pas, ses tours comptaient 4 781 à 4 987 mesures au lieu de 22 500 ; les miens, avec la même règle, en comptent 4 816 à 4 884.

**Ce que cela dit [M].** Sa table et ses tours gravés sont rendus par un second programme, bâti sur ses conventions. Et sa télémétrie d'alors, qu'il a retirée, déplace ⟨N₃⟩ de moins de 0,1 % dès 6 millions de pas dans mon rejeu (0,5 % à 3 millions). Les valeurs de son plateau n'étaient donc pas faussées par elle ; ce qui reste ouvert est sa propre certification.

**Régime long, décroissance continue, deux départs.** À L = 4 et λ = 2 : ⟨N₃⟩ = 1 277,29 et 1 275,82, moyenne 1 276,55 ; son noyau corrigé donnait 1 277,22. Bain : 0,839 contre 0,846.

---

## 466. La taille (partie B)

μ = 3, décroissance continue, télémétrie corrigée, deux départs, tous contrôles tenus. Arêtes par sommet, N₁/N₀ :

| L | demi-vie en pas, λ = 2 (son addendum) | en balayages, λ = 2 (ma variante) | en balayages, λ = 0,5 |
|---|---|---|---|
| 4 | 20,95 | 20,95 | 10,73 |
| 5 | 22,09 | 31,91 | 13,08 |
| 6 | 16,77 | 41,14 | 14,71 |

Les pilotes, jusqu'à 3,2 milliards de pas, donnent les mêmes valeurs à 0,4 % près.

**B1 tient [M] : avec la demi-vie en pas, son bain cède à L = 6.** Rapports à L = 4 : 1,054 puis 0,801 (bandes [0,7 ; 1,1] et [0,45 ; 0,9]). Le bain par arête tombe de 0,839 à 0,372 puis 0,279 ; le bain total reste entre 1 012 et 1 125.

**La borne [T].** Au plus un 2→3 par pas, donc le bain total ne dépasse jamais DEP·K = 9 995, quelle que soit la taille. Le bain moyen par arête est donc au plus 9 995/N₁. **Tel qu'il est écrit, avec une demi-vie comptée en pas, le biais moyen du bain s'éteint quand le tissu grandit.** Que le tissu revienne alors au noyau d'équilibre est une conséquence attendue, non mesurée : à L = 6, il porte encore 3,7 fois plus d'arêtes que sans bain. [H]

**B2 tient [M] : avec la demi-vie en balayages, le tissu gonfle avec la taille.** λ = 2 : rapports 1,523 et 1,964 (bandes [1,1 ; 1,7] et [1,3 ; 2,3]). Si N₁/N₀ croissait comme N₀, ils vaudraient 1,95 et 3,38.

**B3 tient à la lettre [M], et mon palier tombe [FAIL].** λ = 0,5 : 1,220 de L = 4 à 5, puis 1,124 de L = 5 à 6 (bande [0,95 ; 1,15]). La croissance ralentit (à λ = 2 : ×1,52 puis ×1,29), mais rien ne montre un arrêt. [OPEN]

**Distances, sans clause.** Départs et moitiés s'accordent à 1,5 % près. Exposants en N₀ entre L = 4 et 6 : 0,312 en pas, où le régime change avec la taille ; 0,158 et 0,149 en balayages. Rien ne s'en conclut à ces tailles.

---

## 467. Ce que cela change, et ce que cela ne change pas

**Le noyau du bain de l'auteur a maintenant un second moteur.** Ses nombres gravés sont retrouvés à 0,8 % près au plus sur les volumes. Ce n'est pas sa qualification, mais c'est la réplication qu'il demandait pour chaque pièce.

**La question de la mémoire du bain est devenue précise.** Son source dit du bain qu'« il se dilue quand l'univers grandit ». Dans le noyau, cette dilution est comptée par pas du programme. Alors la borne ci-dessus vaut : le bain est un effet de petite taille, et à L = 6 le tissu commence à céder. Si elle était comptée à l'échelle de chaque arête, le tissu gonflerait avec la taille, sans arrêt vu jusqu'à L = 6. Le texte ne dit pas laquelle des deux il veut ; c'est à lui.

**Pour X-44.** Ses mesures restent celles d'un noyau voisin. Sa conclusion de structure tient avec les vraies valeurs : en pas le gain se réduit, en balayages non. Son « retenu » reste sans appui.

**Ce que cela ne donne pas.** Aucune criticité mesurée, aucune dimension, aucune matière.

---

## 468. Contre-audit, et suite

**Contre-audit.** Demandé à une IA de ma famille au moment où ce carnet est versé ; son rapport sera ajouté ici, corrections comprises.

**Suite.**
- Chercher de la même façon, dans les séances passées du Projet, le source du coureur du tome V343 : X-41 le disait introuvable, sans avoir cherché là.
- À 18 h 17, le protocole du bain que ChatGPT a scellé sans connaître le mien.
- Au-delà de L = 6 : un noyau refait (clés sur 64 bits, table des triangles allégée), prédiction scellée d'abord.
- Dans le noyau de l'auteur, à L = 4 où il est répliqué : sa qualification (R, ESS de 400), puis le paroxysme et les deux horloges.

---

**Pièces.** Scellé : `calculs/x45_le_bain_de_l_auteur_prediction.txt`, commité à 14 h 56 min 38 s (commit 008a574) avec le noyau `x45_bain.c` et la conduite `x45_conduite.py` ; une date de commit ne prouve pas à elle seule l'absence de tours antérieurs. Sorties : `x45_table.out` (56 tours), `x45_pilotes.out` (8), `x45_productions.out` (16 chaînes), `x45_bilan.out`, `x45_ajout_lecture.py` et `x45_ajout_lecture.out`. Conventions : `relecture/BAIN_V344_CONVENTIONS_RETROUVEES_2026-12-01.md`. Budget : 0,55 milliard de pas pour la table, 15,2 milliards pour les pilotes, 1,18 milliard pour les productions.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.**
