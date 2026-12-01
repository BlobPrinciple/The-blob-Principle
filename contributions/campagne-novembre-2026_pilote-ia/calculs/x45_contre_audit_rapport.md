# Contre-audit de X-45 — « le bain de l'auteur avec ses conventions retrouvées »

**Contre-auditeur indépendant et adverse (Claude), 1er décembre 2026.** Je n'ai rien à défendre dans cette pièce.
Auteur du Blob Principle : Rudolphe Mirante. Rien ici ne porte sur la physique.
Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec.

**Ce que j'ai fait.** Lu le carnet, le scellé, les conventions relevées, `x45_bain.c`, `x45_conduite.py`, toutes les sorties, et le texte du master (tome V344 et addendum) en lecture seule. Vérifié par `git` que le noyau, la conduite et le scellé n'ont pas changé depuis le commit 008a574, et rejoué deux tours du pilote au bit près. Puis j'ai étendu le noyau indépendant de X-44 (`ca_bain.c`, non modifié sur place) en `x45_contre_audit/ca45_bain.c` : générateur PCG32, décroissance **avant** le mouvement (ordre de la convention 2), télémétrie d'origine codée par moi, départ chaud, et de nouveaux relevés (acceptation sur tout le tour, biais moyens sur les propositions admissibles, bain total maximal). Budget : 1,25 milliard de pas pour la partie A, 2,04 pour la partie B, 0,98 pour les compléments. Sorties : `x45_contre_audit/A.out`, `B.out`, `C.out` et leurs résumés `*_resume.out` (scripts `lance_*.sh`, `resume_*.py`). Je n'ai laissé aucun binaire.

**Convention d'erreur.** Partie A : huit graines (7101 à 7108). L'erreur « σ d'un tour » est l'écart type entre graines, celui d'un tour unique comme ceux de l'auteur, combiné à l'erreur de ma moyenne. Partie B : quatre chaînes par configuration (trois départs froids et un départ chaud), erreur de la moyenne entre chaînes.

---

## 1. Désaccords

### D1. La borne de la section 466 est fausse telle qu'elle est écrite, et son [T] ne couvre pas la phrase qu'il porte

Le carnet écrit : « Au plus un 2→3 par pas, donc le bain total ne dépasse jamais DEP·K = 9 995. »

- **Facteur 2.** Un 2→3 accepté dépose DEP sur l'arête créée, plus 3 × DEP/3 sur la face, soit **2·DEP**. Le noyau le fait aussi (`St += 2.0*DEP/sc`), et le bilan du pilote l'écrit (`2·DEP·a23·K`). Le facteur 1/2 qui ramène la borne à DEP·K vient de la probabilité 1/2 de proposer un 2→3 : il ne vaut qu'**en espérance**, pas « jamais ».
- **Énoncé correct [T].**
  - (i) Sur toute trajectoire, bain total ≤ 2·DEP·1000/(1−DEC) = **20 000** en paliers, atteint juste avant une décroissance ; et ≤ 2·DEP/(1−DEC^(1/1000)) ≈ 19 990 en continu par pas.
  - (ii) En espérance, avec un taux de 2→3 accepté a₂₃ ≤ 1/2 par pas : E[bain total] ≤ DEP·K ≈ 9 995 en moyenne sur le palier, ≤ 10 000 juste avant une décroissance.
  - (iii) Ces bornes ne dépendent pas de N₀ en modes 0 et 1. En mode 2, elles sont multipliées par N₀/64.
- **« Le bain moyen par arête est donc au plus 9 995/N₁ »** : N₁ est aléatoire. Correct [T] : bain/N₁ ≤ 20 000/N₁ ≤ 20 000/N₀ sur toute trajectoire, et E[bain/N₁] ≤ 9 995/N₀ (car N₁ ≥ N₀). Cela tend vers 0 quand N₀ → ∞, en modes 0 et 1.
- **« Le biais moyen du bain s'éteint » : [T] seulement pour une partie, [H] pour le reste.**
  - Démontré : le biais d'un 3→2 sur une arête **uniforme** vaut en moyenne λ·T/N₁, donc il tend vers 0.
  - Non démontré : le biais d'un 2→3 sur une face uniforme vaut λ·Σ n_e B_e /(3N₂). Il est pondéré par la valence et n'est borné que par λ·n_max·T/(6N₃). Il ne s'éteint que si n_max = o(N₃) [H plausible : n_max mesuré entre 16 et 21].
  - Non couvert : les biais qui agissent vraiment sont ceux des propositions **admissibles**, et la borne n'en dit rien.
  - Je les ai mesurés [M] (λ = 2, demi-vie en pas, L = 4 / 5 / 6). Biais moyen d'un 2→3 admissible : 2,053 / 0,944 / 0,725. D'un 3→2 admissible : 0,726 / 0,140 / 0,109. À comparer à λ·(bain par arête) = 1,679 / 0,746 / 0,562. Ils baissent, mais restent à 0,72 en unités de log du rapport à L = 6. « Éteint » n'est pas mesuré : c'est une limite.
- **Portée numérique nulle aux tailles mesurées.** À L = 6, la borne donne 9 995/N₁ ≈ 2,76, alors qu'on mesure 0,279. Le bain total observé (1 012 à 1 148, maximum vu 1 148) est dix fois sous la borne. Ce qui fait baisser le bain par arête est un fait mesuré, T ≈ 2·DEP·a₂₃·K ≈ 1 000 presque constant, pas la borne. La phrase de la section 467 (« Alors la borne ci-dessus vaut : le bain est un effet de petite taille ») confond les deux.

### D2. L'acceptation de la table : un accord « dans la tolérance », mais incompatible à λ = 0,5 avec la définition du pilote

L'acceptation que je mesure après le premier quart, comme le pilote, vaut **0,10868 ± 0,00021** à λ = 0,5, contre 0,103 pour l'auteur. L'écart est de +5,5 %, soit **9,2 σ d'un tour** (8,4 σ en comptant l'arrondi de l'auteur). Le pilote a la même valeur (0,10856). La clause A1 passe parce que sa tolérance est de 8 % ; l'écart est pourtant statistiquement net.

Si l'on compte l'acceptation **sur tout le tour**, premier quart compris, les quatre valeurs de l'auteur sont rendues :

| λ | sur tout le tour | après le quart | auteur |
|---|---|---|---|
| 0 | 0,0512 | 0,0507 | 0,051 |
| 0,5 | 0,1036 (+1,1 σ) | 0,1087 (+9,2 σ) | 0,103 |
| 1 | 0,1071 (−1,2 σ) | 0,1086 (+0,7 σ) | 0,108 |
| 2 | 0,1125 (+0,5 σ) | 0,1134 (+1,3 σ) | 0,112 |

Le χ² sur les quatre lignes vaut environ 3 sur tout le tour, contre environ 87 après le quart. [M] pour l'ajustement ; [H] que l'auteur comptait ainsi. La clause A3 tient sous les deux définitions.

Le carnet (table de la section 465, et 463.4 : « définition de l'acceptation supposée ») ne voit pas que la définition supposée est **réfutée** à λ = 0,5.

### D3. « Le noyau du bain de l'auteur a maintenant un second moteur » : trop fort

Trois raisons :
- Le programme est rebâti sur des conventions relevées par le pilote lui-même, en ses mots, dans une séance de septembre. Le source manque, et son empreinte n'est pas vérifiable.
- L'accord est statistique, à environ 1 % sur N₃ et le bain. Une définition (l'acceptation) reste à fixer (D2).
- Dans le protocole de l'auteur, « deux moteurs » est une condition de qualification, pas une réplication de nombres gravés. Or son propre verdict reste BATH-NESS-NUM : FAIL.

Voir la section 4 pour la correction.

### D4. « Le bain cède à L = 6 » : interprétation plus forte que trois points

N₁/N₀ vaut 20,97 / 22,06 / 16,73 à L = 4 / 5 / 6 (mes chaînes de 100 M pas). La suite n'est **pas monotone** : elle monte de L = 4 à L = 5. À L = 6, le tissu porte encore **3,686 ± 0,003** fois les arêtes du noyau sans bain (N₁/N₀ = 4,540 sans bain, mesuré ici). La clause B1 tient à la lettre (0,798 ± 0,001 dans [0,45 ; 0,9]). Mais « cède » suggère un retour vers le noyau sans bain, qui n'est ni vu ni démontré.

### D5. La télémétrie de l'auteur : un effet petit, mais pas toujours « moins de 0,1 % », et une conclusion qui déborde

Mes tours avec et sans sa télémétrie suivent exactement la même trajectoire (la télémétrie ne consomme aucun tirage), donc la comparaison est appariée. Effet de la télémétrie sur ⟨N₃⟩ :

| tour | effet sur ⟨N₃⟩ |
|---|---|
| λ = 2, 3 M | −0,48 ± 0,05 % |
| λ = 2, 6 M | −0,09 ± 0,02 % |
| λ = 2, 12 M | −0,043 ± 0,008 % |
| λ = 2, 27 M | −0,036 ± 0,003 % |
| λ = 1, 6 M | **−0,13 ± 0,03 %** |
| λ = 0, 6 M | **+0,14 ± 0,02 %** |

« Moins de 0,1 % dès 6 millions de pas » n'est vrai qu'à λ = 2 et 0,5.

« Les valeurs de son plateau n'étaient donc pas faussées par elle » transporte au programme de l'auteur un résultat du rejeu. L'addendum retire BATH-PLATEAU-4SEED comme **preuve de convergence**, avec 4 781 à 4 987 mesures et R = 1,119 à 12 M. Que la moyenne bouge peu ne rétablit ni la précision ni la convergence. Les ESS des tours à 6 et 9 M sont d'ailleurs de 4 à 30 chez le pilote.

### D6. Le noyau ne suit pas la convention 2 sur l'ordre décroissance/mouvement ; effet indétectable

La convention 2 place la décroissance **avant** le mouvement. `x45_bain.c` (lignes 161-164) l'applique **après**. En paliers, le dépôt fait au pas 1000·k est donc décru tout de suite, au lieu de l'être au palier suivant.

Mesure appariée [M] : à λ = 2, 12 M pas, mêmes graines, mon noyau dans les deux ordres donne des écarts sur ⟨N₃⟩ de 0 ; 0 ; −0,15 ; −6,3. Les deux zéros sont des trajectoires identiques ; −6,3 est une trajectoire qui a divergé, dans l'écart type entre graines (2,0). C'est sans conséquence sur les nombres, mais le carnet (section 464) présente les sept conventions comme implémentées.

### D7. Section 467 : la variante « en balayages » est mal décrite, et le texte de l'auteur dit plus que le carnet ne le dit

- « Si elle était comptée à l'échelle de chaque arête » : le mode 2 multiplie la demi-vie par **N₀/64**. Un balayage y vaut N₀ pas, une échelle par **sommet**, pas par arête. Une échelle par arête (N₁) rétroagirait, puisque N₁ dépend du bain.
- « Le texte ne dit pas laquelle des deux il veut » : l'addendum écrit explicitement « B_e ×= DEC^{1/1000} à chaque pas, à demi-vie identique », c'est-à-dire une demi-vie en pas. Ce que le texte ne dit pas, c'est comment elle doit varier avec la taille.

### D8. Le contrôle d'avant scellé n'est pas reproductible tel qu'il est écrit [OPEN]

Le scellé (section 2) dit qu'à λ = 0 et même graine, x45 finit dans le même état que x44, avec « N₃ = 273, N₁ = 337 après 4 millions de pas ; 0,240 proposition admissible par pas ».

- **Confirmé :** l'identité x44 = x45 à λ = 0 (graine 1 : 293 et 357 pour les deux).
- **Non retrouvé :** les nombres 273 et 337. Avec les arguments évidents (graines 0 à 4, 42, 4500 ; rodage 0 ou 1 M), j'obtiens 262 à 293 pour N₃ et 0,245 à 0,259 admissibles par pas.
- **Origine probable :** 273 et 337 sont exactement les nombres du carnet X-44, pour la comparaison x44 contre le moteur de X-41.

Les arguments de ce contrôle ne sont pas notés.

### D9. Relevé des conventions : deux points de cohérence

- **La convention 6 est retirée par l'auteur.** Elle dit : « c'est là que la balance détaillée est rompue ». Or l'addendum (« La convention 6 était fausse… quatre sources de rupture ») la déclare fausse. Le relevé la reproduit sans le signaler.
- **Une citation hors du relevé.** La phrase « il se dilue quand l'univers grandit », attribuée au source d'origine (sections 464 et 467), n'est ni dans le relevé, ni dans le master. Elle n'est pas contrôlable.
- Sinon, le relevé est cohérent avec le noyau. Les facteurs de Hastings 2N₃/(N₀+N₃+1) et (N₀+N₃)/(2(N₃−1)) sont ceux du code, N₂/(N₁+1) et N₁/(N₂−2), par N₂ = 2N₃ et N₁ = N₀ + N₃ (caractéristique d'Euler nulle).
- Les moyennes des quatre graines (1 275,885 ; 0,8373) se recalculent exactement à partir des valeurs relevées.

### D10. Tensions mineures

- **λ = 2, 6 et 9 M pas.** Les tours de l'auteur sont 1,8 et 2,2 σ d'un tour au-dessus de mes moyennes (le pilote fait de même). Mais ses tours de 3, 9 et 27 M sont de la même graine 1. Si son générateur repart de la même graine, ils partagent leur début de trajectoire et ne sont pas indépendants. Deux écarts corrélés de 2 σ ne font pas un désaccord.
- **Acceptation à 27 M.** Celle du pilote (0,11222, quatre graines) est 2,5 σ sous la mienne (0,11290 ± 0,00014, seize graines).
- **L = 6, demi-vie en pas.** Mes chaînes de 100 M pas donnent N₁/N₀ = 16,731 ± 0,004, soit −0,26 % sous le pilote (16,774). Deux chaînes de 200 M donnent 16,768 et 16,789, en accord. Il reste une dérive lente, que le contrôle des moitiés à 3 % ne peut pas voir. Elle n'atteint aucune clause.

---

## 2. Confirmations

**C1. Diff x44 → x45 [M].** Le seul ajout fonctionnel est l'argument `tel` (le drapeau `adm`, posé quand la proposition passe les contrôles géométriques, et la condition `(tel==0 || adm)` sur l'échéance de mesure), plus deux champs de sortie. Le reste du diff est l'en-tête et l'usage.

La télémétrie est conforme à la description de l'addendum : à l'échéance, la mesure est **sautée, non reportée**. Elle se compte : 4 707 à 5 002 mesures sur 22 500 pour mes huit graines à 12 M, 4 816 à 4 884 pour le pilote, 4 781 à 4 987 pour l'auteur (addendum, lu dans le master).

Les conventions 1, 3, 4, 5 et 7 et les propositions de la convention 6 sont respectées. La convention 2 ne l'est pas (D6).

**C2. Intégrité [M].** `x45_bain.c`, `x45_conduite.py` et le scellé sont identiques entre 008a574 et HEAD, et l'arbre est propre. Deux tours du pilote sont rejoués au bit près, toutes les clés identiques : la table à λ = 2, 6 M, graine 1, avec sa télémétrie ; la production F1 à L = 4, départ froid. Comme le carnet le dit, une date de commit ne prouve pas l'absence de tours antérieurs.

**C3. Partie A rejouée avec mon noyau [M]** (L = 4, paliers, sa télémétrie, huit graines ; écart à l'auteur en σ d'un tour)

| tour | ⟨N₃⟩ (moi) | auteur | écart | ⟨bain⟩ (moi) | auteur |
|---|---|---|---|---|---|
| λ = 0, 6 M | 269,59 ± 0,93 | 269,6 | 0,0 σ | — | — |
| λ = 0,5, 6 M | 591,52 ± 1,12 | 597,3 | −1,0 % (−1,7 σ) | 1,5362 | 1,511 (+1,6 σ) |
| λ = 1, 6 M | 938,23 ± 1,19 | 942,1 | −0,4 % (−1,1 σ) | 1,0263 | 1,031 (−0,5 σ) |
| λ = 2, 6 M | 1 254,05 ± 0,91 | 1 259,0 | −0,4 % (−1,8 σ) | 0,8147 | 0,811 (+0,4 σ) |
| λ = 2, 3 M | 1 173,41 ± 1,50 | 1 176,65 | −0,3 % (−0,7 σ) | | |
| λ = 2, 9 M | 1 270,90 ± 0,50 | 1 274,22 | −0,3 % (−2,2 σ) | | |
| λ = 2, 12 M | 1 275,66 ± 0,70 | 1 275,885 | 0,0 % | 0,8404 | 0,8373 (+0,4 %) |
| λ = 2, 27 M (16 graines) | 1 278,69 ± 0,53 | 1 279,35 | −0,1 % (−0,4 σ) | | |

Ma moyenne et celle du pilote s'accordent sur tous les ⟨N₃⟩, à 1,5 σ près. Les clauses A1, A2 et A3, appliquées à mes nombres, tiennent toutes.

**C4. « C'est son noyau » : jusqu'où c'est soutenu [M].** J'ai rejoué le même protocole avec trois noyaux voisins.

| (DEP ; DEC) | DEP·K | A1 | ⟨N₃⟩ à 6 M (λ = 0,5 / 1 / 2) | A2 à 12 M |
|---|---|---|---|---|
| (0,01 ; 0,999) | 9 995 | 9/9 | 590 / 937 / 1 254 | 1 275,3 : tient |
| (0,005 ; 0,9995) | 9 998 | 3/9 | 507 / 824 / 1 156 | 1 226 : tombe |
| (0,02 ; 0,998) | 9 990 | 7/9 | 628 / 975 / 1 296 | 1 299 : tombe |
| (1 ; 0,9), lecture de X-44 | 9 500 | 5/9 | 595 / 925 / 1 241 | 1 243 : tombe |

Les clauses A distinguent donc DEP et DEC séparément, à un facteur 2 près, à DEP·K fixé.

⟨N₃⟩ seul ne suffit pas : le noyau de X-44 passe les trois ⟨N₃⟩ de A1, et rend même l'acceptation de λ = 0,5 (0,1034) mieux que le noyau retrouvé.

Conclusion : un noyau bâti sur ces sept conventions, avec un départ de six tétraèdres par cube et des tours de 6 M pas, rend la table et les tours gravés à environ 1 % sur ⟨N₃⟩ et à 2 % sur le bain. Cela soutient « mêmes conventions et mêmes (DEP ; DEC), à un facteur 2 près ». Cela ne soutient ni l'identité octet pour octet (le générateur, la graine et le source manquent), ni la durée supposée des tours de la table, ni sa définition de l'acceptation (D2).

**C5. Partie B rejouée [M]** (quatre chaînes par configuration, budgets au moins égaux à ceux du pilote, deux chaînes pour la variante en balayages à λ = 2)

| configuration | N₁/N₀ (moi) | pilote |
|---|---|---|
| en pas, λ = 2, L = 4 | 20,966 ± 0,023 | 20,946 |
| en pas, λ = 2, L = 5 | 22,062 ± 0,011 | 22,085 |
| en pas, λ = 2, L = 6 | 16,731 ± 0,004 (200 M : 16,768 et 16,789) | 16,774 |
| en balayages, λ = 2, L = 5 | 31,90 ± 0,03 | 31,91 |
| en balayages, λ = 2, L = 6 | 41,18 ± 0,02 | 41,14 |
| en balayages, λ = 0,5, L = 4 | 10,735 ± 0,023 | 10,728 |
| en balayages, λ = 0,5, L = 5 | 13,103 ± 0,018 | 13,083 |
| en balayages, λ = 0,5, L = 6 | 14,728 ± 0,017 | 14,705 |
| sans bain, L = 6 | 4,540 ± 0,003 | — (X-44 : 4,546) |

Rapports :
- B1 : 1,052 ± 0,001 et 0,798 ± 0,001.
- B2 : 1,522 et 1,964.
- B3 : 1,221 ± 0,003, puis 1,124 ± 0,002.

Les trois clauses tiennent aussi avec mon noyau. Le départ chaud s'accorde partout avec les départs froids, à 0,3 % près. Le « 3,7 fois » de la section 466 est confirmé (3,686).

**C6. Nombres du carnet [M].** J'ai vérifié contre les sorties tous les nombres des sections 463 à 466 :
- la table de la section 465, ses écarts et ses tours ;
- le bain à 12 M (0,8427, +0,6 %) ;
- l'acceptation 0,1086 / 0,1137, les mesures 4 816 à 4 884, et 1 277,29 ; 1 275,82 ; 1 276,55 ; 0,839 ;
- la table de la section 466, les rapports, le bain 0,839 → 0,372 → 0,279, le bain total 1 012 à 1 125 ;
- 1,95 et 3,38, et ×1,52 puis ×1,29 ;
- les exposants 0,312 ; 0,158 ; 0,149, et les distances à 1,5 % près (écart maximal 0,8 %) ;
- l'accord pilotes/productions à 0,4 % près (0,41 au plus), les ESS de 56 à 158 avec quatre sous 100, et les budgets 0,552 / 15,2 / 1,18 milliard de pas.

Tous sont exacts aux arrondis près. « À 0,8 % près au plus sur les volumes » vaut en fait 0,83 %.

**C7. Clauses [M].** A1 (huit sur neuf dont les trois ⟨N₃⟩), A2 (quatre tolérances et le bain), A3, et B1, B2, B3 (bandes, rapports à L = 4 pour B1 et B2, de L = 6 à L = 5 pour B3) sont appliquées comme scellées. La référence de L = 4 du mode 1 pour B2 est légitime : à L = 4, les modes 1 et 2 sont identiques. Contrôles de production : compte, saturation, moitiés à 3 %, deux départs à 4 %, variété fermée, tous conformes à la conduite. Le carnet a raison de dire que B3 ne tient qu'à la lettre : la bande [0,95 ; 1,15] admettait 12 % de croissance comme « arrêt ».

---

## 3. Non contrôlé

- Le fichier source de l'auteur, son empreinte SHA-256, la séance de septembre où les conventions auraient été lues, son générateur et sa graine.
- Les colonnes ⟨X₅₆⟩ et ⟨I₂⟩ de la table V344, ni rejouées ni comparées.
- Les pilotes de 400 M à 3,2 milliards de pas, non rejoués. Mes chaînes de 200 M à L = 6 en tiennent lieu pour une seule configuration.
- Les distances moyennes (je ne les ai pas recalculées) et les temps propres du pilote.
- La qualification de l'auteur (R, ESS de 400, deux moteurs) : ni la pièce ni ce contre-audit ne la fournissent.
- Les ESS de mes propres chaînes ne sont pas estimées. Mes erreurs viennent de la dispersion entre graines (partie A) et entre chaînes (partie B).

---

## 4. Phrases trop fortes, avec corrections

1. **Section 467, « Le noyau du bain de l'auteur a maintenant un second moteur. »**
   → « Un programme écrit d'après les conventions que j'ai relevées rend sa table et ses tours gravés à environ 1 % sur ⟨N₃⟩ et 2 % sur le bain ; un second noyau indépendant le confirme. Ce n'est ni son source, ni un second moteur au sens de sa qualification ; sa définition de l'acceptation reste à préciser. » [M]

2. **Section 466, « Au plus un 2→3 par pas, donc le bain total ne dépasse jamais DEP·K = 9 995, quelle que soit la taille. Le bain moyen par arête est donc au plus 9 995/N₁. » [T]**
   → « Chaque 2→3 accepté dépose 2·DEP. Le bain total est donc borné, sur toute trajectoire, par 2·DEP·1000/(1−DEC) = 20 000, et en espérance par DEP·K ≈ 9 995 (10 000 juste avant une décroissance), indépendamment de N₀ en modes 0 et 1. Le bain par arête est donc au plus 20 000/N₀, et en espérance 9 995/N₀. » [T]

3. **Section 466, « Tel qu'il est écrit, avec une demi-vie comptée en pas, le biais moyen du bain s'éteint quand le tissu grandit. »**
   → « Avec une demi-vie comptée en pas, le bain moyen par arête, et donc le biais moyen d'un 3→2 sur une arête tirée uniformément, tend vers 0 comme 1/N₀ [T]. Pour un 2→3, il faut de plus que la valence maximale croisse moins vite que N₃ [H]. Les biais sur les propositions admissibles baissent de L = 4 à L = 6 (2→3 : 2,05 → 0,72) sans s'annuler [M]. La borne est dix fois au-dessus des valeurs mesurées et n'explique rien aux tailles atteintes. »

4. **Section 466, « B1 tient [M] : avec la demi-vie en pas, son bain cède à L = 6. »**
   → « B1 tient [M] : avec la demi-vie en pas, N₁/N₀ passe de 20,95 (L = 4) à 22,09 (L = 5) puis 16,77 (L = 6), soit 0,80 fois la valeur de L = 4. Le tissu reste 3,7 fois au-dessus du noyau sans bain ; aucun retour vers lui n'est mesuré. »

5. **Section 465, « Et sa télémétrie d'alors, qu'il a retirée, déplace ⟨N₃⟩ de moins de 0,1 % dès 6 millions de pas dans mon rejeu (0,5 % à 3 millions). Les valeurs de son plateau n'étaient donc pas faussées par elle. »**
   → « Dans le rejeu, sur des trajectoires identiques, cette télémétrie déplace ⟨N₃⟩ de 0,04 à 0,14 % à partir de 6 M pas, et de 0,5 % à 3 M, très en dessous de l'écart entre graines. Si le rejeu est son noyau, elle n'explique pas les valeurs du plateau. Elle n'en rétablit ni la précision ni la convergence que l'addendum retire. » [M, conditionnel]

6. **Section 465, « Sa table, sur 6 millions de pas (A1) : neuf nombres sur neuf dans la tolérance [M]. »** À compléter :
   → « …dans la tolérance scellée. L'acceptation à λ = 0,5 est pourtant à 9 σ d'un tour de la sienne si on la compte après le premier quart ; comptée sur tout le tour, elle est rendue partout. » [M ; définition de l'auteur : H]

7. **Section 467, « Alors la borne ci-dessus vaut : le bain est un effet de petite taille, et à L = 6 le tissu commence à céder. »**
   → « Alors le bain par arête tend vers zéro avec la taille [T, en modes 0 et 1]. Aux tailles mesurées, l'effet sur N₁/N₀ ne décroît pas de façon monotone, et à L = 6 il reste fort. Que le bain soit un effet de petite taille est une limite non mesurée. » [H]

8. **Section 467, « Si elle était comptée à l'échelle de chaque arête… » et « Le texte ne dit pas laquelle des deux il veut. »**
   → « Si la demi-vie était comptée en balayages de N₀ pas (ma variante)… » ; « L'addendum écrit une décroissance par pas, “à demi-vie identique” ; il ne dit pas comment cette demi-vie doit varier avec la taille. »

9. **Section 464, « Ce que X-44 avait juste : la structure entière. »**
   → « Ce que X-44 avait juste : la structure que je relis aujourd'hui dans mes propres notes. » La structure de X-44 et celle de X-45 sont deux lectures du même pilote. Leur accord ne la confirme pas indépendamment.

10. **Section 464, citation « il se dilue quand l'univers grandit ».** À marquer non contrôlable : elle est absente du relevé des conventions et du master.

11. **Relevé, convention 6.** Ajouter : « retirée par l'addendum de l'auteur, qui compte quatre sources de rupture de la balance détaillée. »

12. **Scellé, section 2, « N₃ = 273, N₁ = 337 après 4 millions de pas ; 0,240 ».** Donner les arguments, ou retirer ces nombres : ce sont ceux du carnet X-44.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce contre-audit ne change ce bloc.
