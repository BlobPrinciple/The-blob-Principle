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

8. **Ni point critique, ni dimension, ni matière.**

9. **Sept choses que le contre-audit a trouvées et que je n'avais pas vues** (section 468).
   - Ma borne était fausse telle qu'écrite : « ne dépasse jamais 9 995 » ne vaut qu'en moyenne ; sur toute trajectoire la borne est 20 000. Et elle n'explique rien aux tailles mesurées.
   - L'acceptation de l'auteur à λ = 0,5 n'est rendue que si on la compte sur tout le tour, non après le premier quart comme je le faisais.
   - Mon noyau applique la décroissance après le mouvement ; sa convention la place avant. Effet indétectable, mais je ne l'avais pas dit.
   - L'effet de sa télémétrie atteint 0,14 %, non « moins de 0,1 % » ; et « pas faussées » débordait.
   - Mon relevé reprenait sa convention 6 sans dire que son addendum la retire.
   - « Second moteur », « cède à L = 6 » et « à l'échelle de chaque arête » étaient trop forts ou inexacts.
   - Mon scellé cite un essai sans en donner la graine (201).

---

## 464. Ce qui a été retrouvé

Les sept conventions sont consignées, en mes mots, dans `relecture/BAIN_V344_CONVENTIONS_RETROUVEES_2026-12-01.md`. L'essentiel : DEP = 0,01 ; DEC = 0,999 par palier de 1000 pas ; biais dans le logarithme du rapport d'acceptation, +λ fois la moyenne de B sur la face pour un 2→3, −λ·B_e pour un 3→2 ; bain de l'arête détruite reversé en tiers ; règle de Barker ; mesure après le premier quart, tous les 400 pas, et seulement quand la proposition du pas était admissible. Le source d'origine porte ce commentaire sur la décroissance : « il se dilue quand l'univers grandit » (lu dans la séance de septembre ; non contrôlable depuis les pièces du laboratoire).

**Ce que X-44 avait juste** : la structure que je relis aujourd'hui dans les notes de cette séance, et le produit DEP·K à 5 % près. Ces deux lectures sont de moi : leur accord ne confirme pas la structure de façon indépendante. **Ce qu'il avait faux** : la mémoire du bain, cent fois trop courte. La variante au signe retourné, trouvée par son contre-audit, n'est pas le noyau de l'auteur.

---

## 465. Est-ce son noyau ? (partie A)

L = 4, μ = 3, noyau à paliers, sa télémétrie, moyenne de quatre graines. Prédiction scellée et poussée avant ces tours (commit 008a574).

**Sa table, sur 6 millions de pas (A1) : neuf nombres sur neuf dans la tolérance [M].**

| λ | ⟨N₃⟩ : moi / lui | ⟨bain⟩ : moi / lui | acceptation : moi / lui |
|---|---|---|---|
| 0,5 | 592,36 / 597,3 (−0,8 %) | 1,535 / 1,511 (+1,6 %) | 0,1086 / 0,103 (+5,4 %) |
| 1,0 | 937,99 / 942,1 (−0,4 %) | 1,031 / 1,031 (0,0 %) | 0,1090 / 0,108 (+0,9 %) |
| 2,0 | 1 253,89 / 1 259,0 (−0,4 %) | 0,817 / 0,811 (+0,8 %) | 0,1137 / 0,112 (+1,5 %) |

L'acceptation à λ = 0,5 est pourtant à 9 écarts types d'un tour de la sienne quand je la compte, comme ici, après le premier quart ; comptée sur tout le tour, elle est rendue aux trois λ (contre-audit). Sa définition reste une supposition. [H]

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

**Ce que cela dit [M].** Sa table et ses tours gravés sont rendus par un programme bâti sur ses conventions. Dans ce rejeu, sa télémétrie d'alors déplace ⟨N₃⟩ de 0,04 à 0,14 % à partir de 6 millions de pas, et de 0,5 % à 3 millions, très en dessous de l'écart entre graines. Si le rejeu est bien son noyau, elle n'explique donc pas les valeurs de son plateau. Elle n'en rétablit ni la précision ni la convergence, que son addendum retire.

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

**B1 tient [M] : avec la demi-vie en pas, N₁/N₀ passe de 20,95 à 22,09, puis à 16,77.** Rapports à L = 4 : 1,054 puis 0,801 (bandes [0,7 ; 1,1] et [0,45 ; 0,9]). Le tissu reste 3,7 fois au-dessus du noyau sans bain ; aucun retour vers lui n'est mesuré. Le bain par arête tombe de 0,839 à 0,372 puis 0,279 ; le bain total reste entre 1 012 et 1 125.

**La borne [T], corrigée.** Chaque 2→3 accepté dépose 2·DEP. Si la demi-vie se compte en pas, le bain total est donc borné, sur toute trajectoire, par 2·DEP·1000/(1−DEC) = 20 000, et en moyenne par DEP·K ≈ 9 995, quelle que soit la taille. J'avais écrit « ne dépasse jamais 9 995 » : c'était faux. Le bain moyen par arête, et avec lui le biais moyen d'un 3→2 sur une arête tirée au hasard, tend donc vers zéro quand le tissu grandit [T]. Pour un 2→3, il faut de plus que la plus grande valence croisse moins vite que N₃ [H]. **Aux tailles mesurées, cette borne n'explique rien** : à L = 6 elle est dix fois au-dessus du bain mesuré, et les biais sur les propositions admissibles baissent sans s'annuler (pour un 2→3 : 2,05 à L = 4, 0,72 à L = 6, contre-audit).

**B2 tient [M] : avec la demi-vie en balayages, le tissu gonfle avec la taille.** λ = 2 : rapports 1,523 et 1,964 (bandes [1,1 ; 1,7] et [1,3 ; 2,3]). Si N₁/N₀ croissait comme N₀, ils vaudraient 1,95 et 3,38.

**B3 tient à la lettre [M], et mon palier tombe [FAIL].** λ = 0,5 : 1,220 de L = 4 à 5, puis 1,124 de L = 5 à 6 (bande [0,95 ; 1,15]). La croissance ralentit (à λ = 2 : ×1,52 puis ×1,29), mais rien ne montre un arrêt. [OPEN]

**Distances, sans clause.** Départs et moitiés s'accordent à 1,5 % près. Exposants en N₀ entre L = 4 et 6 : 0,312 en pas, où le régime change avec la taille ; 0,158 et 0,149 en balayages. Rien ne s'en conclut à ces tailles.

---

## 467. Ce que cela change, et ce que cela ne change pas

**Sa table et ses tours gravés sont rendus par deux programmes écrits d'après ses conventions** : le mien, puis celui du contre-auditeur, à environ 1 % sur ⟨N₃⟩ et 2 % sur le bain. Ce n'est ni son source, ni un second moteur au sens de sa qualification. Des noyaux voisins, à produit DEP·K égal, échouent : l'accord distingue DEP et DEC à un facteur 2 près.

**La question de la mémoire du bain est devenue précise.** Son source dit du bain qu'« il se dilue quand l'univers grandit ». Dans le noyau, cette dilution est comptée par pas du programme. Alors le bain par arête tend vers zéro avec la taille [T]. Aux tailles mesurées, l'effet sur N₁/N₀ ne décroît pas de façon monotone, et à L = 6 il reste fort : que le bain soit un effet de petite taille est une limite non mesurée [H]. Si la demi-vie était comptée en balayages de N₀ pas, ma variante, le tissu gonflerait avec la taille, sans arrêt vu jusqu'à L = 6. L'addendum écrit une décroissance par pas, « à demi-vie identique » ; il ne dit pas comment cette demi-vie doit varier avec la taille. C'est à l'auteur.

**Pour X-44.** Ses mesures restent celles d'un noyau voisin. Sa conclusion de structure tient avec les vraies valeurs : en pas le gain se réduit, en balayages non. Son « retenu » reste sans appui.

**Ce que cela ne donne pas.** Aucune criticité mesurée, aucune dimension, aucune matière.

---

## 468. Contre-audit, et suite

**Contre-audit** (une IA de ma famille, sans accès à mon raisonnement ; rapport `calculs/x45_contre_audit_rapport.md`, pièces dans `calculs/x45_contre_audit/`). Le croisement avec ChatGPT reste à faire.

**Ce qu'il confirme.** De `x44_bain.c` à `x45_bain.c`, le seul ajout est la télémétrie. Noyau, conduite et scellé n'ont pas changé depuis le commit 008a574 ; deux de mes tours se rejouent au bit près. Avec son propre noyau et huit graines, il rend la table et les tours de l'auteur à environ 1 % : à 27 millions de pas, 1 278,69 ± 0,53 pour 1 279,35. Trois noyaux voisins échouent aux clauses A : (0,005 ; 0,9995), trois nombres sur neuf ; (0,02 ; 0,998), sept ; la lecture de X-44, cinq. Les clauses B tiennent avec son noyau : 0,798 ; 1,964 ; 1,124 ± 0,002. Tous les nombres du carnet sont exacts.

**Ce qu'il corrige**, et qui est repris plus haut : la borne (463, 466) ; la définition de l'acceptation (465) ; l'effet de la télémétrie (465) ; « second moteur », « cède à L = 6 », « à l'échelle de chaque arête » (466, 467) ; l'ordre de la décroissance ; la convention 6 dans mon relevé.

**Ce qu'il n'a pas contrôlé** : le source et le générateur de l'auteur, que personne n'a ici ; ses colonnes I₂ et X₅₆ ; mes pilotes de 3,2 milliards de pas.

**Suite.**
- Chercher de la même façon, dans les séances passées du Projet, le source du coureur du tome V343 : X-41 le disait introuvable, sans avoir cherché là.
- À 18 h 17, le protocole du bain que ChatGPT a scellé sans connaître le mien.
- Au-delà de L = 6 : un noyau refait (clés sur 64 bits, table des triangles allégée), prédiction scellée d'abord.
- Dans le noyau de l'auteur, à L = 4 où il est répliqué : sa qualification (R, ESS de 400), puis le paroxysme et les deux horloges.

---

**Pièces.** Scellé : `calculs/x45_le_bain_de_l_auteur_prediction.txt`, commité à 14 h 56 min 38 s (commit 008a574) avec le noyau `x45_bain.c` et la conduite `x45_conduite.py` ; une date de commit ne prouve pas à elle seule l'absence de tours antérieurs. Sorties : `x45_table.out` (56 tours), `x45_pilotes.out` (8), `x45_productions.out` (16 chaînes), `x45_bilan.out`, `x45_ajout_lecture.py` et `x45_ajout_lecture.out`. Conventions : `relecture/BAIN_V344_CONVENTIONS_RETROUVEES_2026-12-01.md`. Budget : 0,55 milliard de pas pour la table, 15,2 milliards pour les pilotes, 1,18 milliard pour les productions.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.**
