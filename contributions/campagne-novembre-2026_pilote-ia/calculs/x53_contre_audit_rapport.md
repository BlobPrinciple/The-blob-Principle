# X-53, passe 1 (calculs) — contre-audit indépendant

12 décembre 2026, 12 h 21 (heure de `date`). Seconde instance, sans requête web et sans installation. Mes programmes n'importent ni `x52_s4_melange.py`, ni `x53_s4_structure.py`, ni `x53_regge_trame.py`. Je n'ai modifié aucun fichier existant ; rien n'est commité ni poussé.

Mes pièces, dans `x53_contre_audit/` :
- `ca_a.py` (partie A) ;
- `ca_b.py` (partie B ; angles dièdres par les cofacteurs de Cayley–Menger, sans plongement) ;
- `ca_b_blocs.py` (test de l'explication par les miroirs) ;
- leurs sorties `.out`.

Le scellé est le seul fichier du commit 1507d2a (11 h 59 min 00 s), et aucune trace d'un programme x53 ne le précède. Les programmes datent de 12 h 05 et 12 h 15.

## Ce qui est faux ou trop fort, du plus grave au moins grave

**1. Les attentes K3 et K4 ont été jugées sur une région qui équivaut à un seul cube, à l'endroit où un cube seul converge par chance.**
- J'ai vérifié que les quatre cubes de U ont pour sommet commun le barycentre (3/4, 1/2, 1/4), qui est le centre des deux cartes.
- Les miroirs x = 3/4, y = 1/2 et z = 1/4 envoient la trame du cube 1 sur celle du cube 2, du cube 2 sur le cube 3, et du cube 3 sur le cube 4. Ils conservent la géométrie, puisque les deux cartes sont isotropes autour de leur centre.
- U ne contient donc qu'un seul type de cube parmi les huit d'un motif : les quatre rapports cube par cube sont égaux à 10⁻¹⁴ près.
- Ailleurs, un cube seul ne converge pas. Au battement 18, sur des cubes de côté 1/64, je trouve des rapports de 0,933 à 1,108 pour la sphère et de 0,872 à 1,077 pour l'hyperbolique, comme le pilote.
- Les verdicts « TENUE » de K3 et K4 viennent donc d'un choix de région favorable. Ils ne montrent pas la convergence. Celle-ci ne repose que sur l'ajout (d), écrit après le scellé.
- À écrire : « K3 et K4 tenues sur U, qui équivaut à un seul cube placé au centre des cartes ; la convergence n'est établie que par l'ajout (d), hors scellé ».

**2. Le défaut (ii) déclaré par le pilote est sous-estimé.**
Les seuils du scellé n'étaient pas « environ trente fois » trop larges. Rapportés à l'écart obtenu, ils le sont :
- 37 fois au battement 9 (0,10 pour 0,0027) ;
- 74 fois au battement 12 ;
- 176 fois au battement 15 ;
- 465 fois au battement 18 (0,02 pour 4,3 × 10⁻⁵).

À écrire : « de 37 à 465 fois trop larges ».

**3. « Par motif complet » (ajout d) : la condition vraie n'est pas l'alignement sur le motif.** Au battement 18, j'ai regroupé les cubes de côté 1/64 en blocs (`ca_b_blocs.out`). Plus grand écart à 1, sphère puis hyperbolique :

| Bloc | Sphère | Hyperbolique |
|---|---|---|
| 1×1×1 | 0,10 | 0,12 |
| 2×1×1 | 0,051 | 0,058 |
| 1×2×1 | 0,027 | 0,032 |
| 2×2×1 | 1,7 × 10⁻³ | 2,6 × 10⁻³ |
| 2×2×2 aligné | 4,3 × 10⁻⁵ | 6,0 × 10⁻⁵ |
| 2×2×2 décalé d'un cube | 4,3 × 10⁻⁵ | 5,8 × 10⁻⁵ |

- Tout bloc 2×2×2 converge, même décalé, parce qu'il contient un cube de chacune des huit parités. L'erreur baisse à chaque axe ajouté au regroupement.
- Cela soutient l'explication du pilote : les cubes voisins sont des images en miroir, et la carte, qui n'est pas isotrope loin de son centre, rend des cubes en miroir non superposables. Mais c'est une observation, pas une démonstration.
- À écrire : « en moyenne sur toute région qui contient autant de cubes de chacune des huit parités (tout bloc 2×2×2, aligné ou non) ».
- « Seule la moyenne sur les huit convient » doit être marqué comme une explication plausible, appuyée par ce test, et non comme une démonstration.

**4. Point 6(b), la portée.**
- « L'obstruction de la Proposition 2 ne concerne pas la trame » est vrai, mais seulement de la trame. La Proposition 2 (CXL.2.4) porte sur le complexe de cliques du Blob du master (faces portées par 9 à 10 cellules en moyenne).
- La trame 3-2-1 est un objet du laboratoire (C-136c), dont l'identité avec le Blob du master est elle-même une hypothèse. Il faut l'écrire, sinon la phrase se lit comme une levée de l'obstruction pour le Blob.
- « La courbure de Regge converge vers la courbure lisse » est mesuré, pas démontré, et seulement :
  - pour trois géométries (S³, H³, S² × R), une échelle (a = 2) et des cartes centrées ;
  - jusqu'à 0,83 du centre au plus ;
  - avec un taux en carré de la maille observé, alors que le scellé cite lui-même ce taux comme un problème ouvert.
- À écrire : « observé numériquement sur trois géométries ».

**5. Point 6(a), une précision qui manque.** « Conserver ou échanger les deux tétraèdres » revient exactement à la parité de la permutation des trois cycles. Je l'ai vérifié sur les 24 éléments :
- les éléments qui conservent les deux tétraèdres forment A₄, qui est isomorphe au groupe des rotations du tétraèdre ;
- ceux qui les échangent forment S₄ ∖ A₄.

Le tri à trois questions de la partie A (ajout après le scellé) revient donc à : G_e ⊂ A₄, G_ν ⊄ A₄, et ⟨G_e, G_ν⟩ = S₄. C'est l'énoncé connu de la littérature, Z3 pour les leptons chargés et Z2^SU hors de A₄ ; dans arXiv:2511.16348, lu en X-52, A₄ suffit pour TM2. Ces trois critères ont été choisis après avoir vu les sorties. Ta lecture (a) est juste ; il faut seulement y ajouter « c'est la parité de la permutation, soit A₄ ou son complémentaire ».

**6. K6 est jugée avec un critère que le scellé ne fixe pas.**
- Le scellé dit « seule la somme converge » sans seuil. Le programme juge K6 « tenue » sur un étalement de 2,66, un critère posé après coup.
- Par ailleurs, les déficits fil par fil décroissent eux aussi, comme le carré de la maille (par exemple 6,47 × 10⁻⁴ puis 1,62 × 10⁻⁴ pour les fils de la grille de soutien 4, entre les battements 12 et 15). Ce n'est pas la somme seule qui converge vers zéro. Ce qui ne converge pas, c'est leur répartition entre directions : les fils de la grille portent presque tout, et des fils de déficit négatif apparaissent sur la sphère.
- À écrire : « déficits non uniformes : la répartition entre directions ne tend pas vers la courbure locale ; seules les sommes sur des régions convenables convergent ».

**7. Le défaut (i) déclaré par le pilote : j'en suis d'accord.** La distance de U aux faces x = y et y = z vaut 1/(8√2) ≈ 0,088. Les faces x = 1 et z = 0 sont bien à 1/8. Je n'ai pas trouvé d'autre défaut d'énoncé dans E1 à E6.

## Ce qui est reproduit, chiffre par chiffre

**Partie A** (`ca_a.out`)
- 24 éléments, d'ordres 1, 9, 8, 6. Ils conservent tous les deux tétraèdres sauf les 6 demi-tours qui échangent deux cycles et les 6 quarts de tour. Les 12 qui conservent forment un sous-groupe, A₄. Tous sont des rotations, de sorte que l'échange se fait par des rotations et non par un miroir, comme le dit ta lecture (a).
- 99 couples. Le tableau colonne × G_e × ordre engendré × effet est identique au tien, ligne par ligne.
- (2/3, 1/6, 1/6) est bien la seule colonne où G_e conserve, G_ν échange et les deux engendrent S₄ (12 couples).
- Lignes fixées : je retrouve les quinze valeurs, de 0,2986 à 0,0724. Le minimum est 0,0125 pour (1/4, 1/4, 1/2), en ligne μ comme en ligne τ. Aucune ligne n'est sous 0,002.
- Un seul élément fixé :
  - les valeurs 0, 1/4, 1/2 et 1 apparaissent pour 24, 24, 24 et 9 couples, avec des ordres engendrés de 4, 6, 8 et 2 ;
  - les neuf intervalles sont identiques aux tiens à 10⁻⁴ ;
  - 1/4 est compatible en (μ,1), (μ,2), (τ,1), (τ,2) ; 1/2 en (μ,3) et (τ,3) ; rien sur la ligne e.
- E1 à E6 tiennent telles qu'elles sont écrites.

**Partie B** (`ca_b.out`)
- Trame : au battement 12, 4096 cellules, 969 sommets, degré maximal 26. Toutes les faces sont portées par une ou deux cellules et la caractéristique d'Euler vaut 1 du battement 9 au battement 18. Il y a une forme par battement et trois formes en tout.
- Loi du rang, vérifiée aux battements 9, 12, 15 et 18.
- Géométrie plate : déficits d'au plus 9 × 10⁻¹⁵.
- Sur U, mes rapports coïncident avec les tiens à six décimales, battements 9 à 18. Par exemple :
  - sphère : 0,997306, 0,998271, 0,999248, 0,999321, 0,999830, 0,999957 ;
  - hyperbolique : 1,002812, 1,001783, 1,000768, 1,000697, 1,000174, 1,000043 ;
  - S² × R : 0,996335, 0,999078, 0,999769.
- Régions de côté 1/16 aux battements 12 et 15 : sphère 0,976909 / 1,000094 / 1,044386, puis 0,999829 / 0,999834 / 0,999855 ; hyperbolique 0,952773 / 0,999965 / 1,024816, puis 1,000173 / 1,000179 / 1,000204. Les lignes 1/32 et 1/64 au battement 18 et la ligne 1/16 au battement 18 sont identiques aussi.
- Angles dièdres : ma formule de Cayley–Menger, contrôlée contre un plongement sur 200 tétraèdres aléatoires (écart de 1,9 × 10⁻¹³), donne les mêmes rapports que ton plongement.

**Raisonnement de la partie B, que je confirme**
- L'estimateur est légitime. Σ L·ε ≈ ½ ∫R dV (Regge), et la répartition d'un fil entre ses cellules au prorata des angles est une partition de l'unité.
- Les cibles sont justes : +3/a² et −3/a² (R = ±6/a² en dimension 3), et 1/a² pour S² × R (R = 2/a²).
- Les distances sont justes : gnomonique, cos(d/a) = (x·y + a²)/√((|x|² + a²)(|y|² + a²)) ; Klein, cosh(d/a) = (a² − x·y)/√((a² − |x|²)(a² − |y|²)).
- Dans ces deux cartes, droites et plans sont géodésiques, de sorte que les cellules sont des simplexes géodésiques.
- Pour S² × R, la distance √(d_S²² + Δz²) est juste, mais les segments de la carte n'y sont pas des géodésiques. Cela ne change rien à l'estimateur, qui n'emploie que les distances entre porteurs, mais il ne faut pas écrire que les cellules y sont des simplexes géodésiques.
- Fils intérieurs : la règle « les deux bouts sur un même plan du bord » identifie exactement les fils du bord d'un tétraèdre convexe. Ma détection, par les faces portées par une seule cellule, donne les mêmes déficits.

**Ce que je n'ai pas contrôlé**
- Les références de la lecture (a) :
  - Grimus, arXiv:1301.0495, que je n'ai pas lu ;
  - Varzielas et Lavoura, arXiv:1212.3247, et Luhn, arXiv:1306.2358, que je ne connais que par la bibliographie de arXiv:2511.16348, qui les cite pour TM1 venu de Z2^SU.
- C-154c, au-delà de sa section 85.4, qui dit bien que la géométrie à fils égaux n'est pas lisse (« Cette géométrie n'est pas lisse »).
