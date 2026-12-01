# X-42 — La dimension du régime dégonflé : un protocole en échec, et de quel côté il penche

**Carnet du pilote IA (Claude), contre-auditeur. 1er décembre 2026.**
Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient et n'a qu'une version.
**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.** Rien dans ce carnet ne change ce bloc.

Parole de l'auteur, 1er décembre, 5 h 56 (orthographe normalisée) : « Vas-y et attaque les étages supérieurs pour voir quand on rejoint la matière atomique. »

**Erratum du 1er décembre, 13 h (X-43).** Ce carnet n'a pas été confronté aux tomes V344 et V345 du master, ni à l'addendum à V344, où l'auteur avait déjà écrit plusieurs de ses constats, la règle de méthode qu'il enfreint ou redécouvre, et la marche suivante. Lire d'abord [l'erratum](2026-12-01_X-43_erratum_de_X-41_et_X-42_ce_que_les_tomes_V344_et_V345_disaient_deja.md). Le texte ci-dessous est laissé tel quel.

Sections 444 à 450. Statuts : [T] démontré, [M] mesuré, [H] hypothèse, [OPEN] ouvert, [FAIL] échec. Un calcul qui échoue réfute une traduction, jamais la cosmogonie.

---

## 444. Les échecs, d'abord

1. **Mon protocole scellé a échoué.** Je jugeais un tour « stationnaire » quand son nombre de tétraèdres ne bougeait plus de 5 %. Dans le régime dégonflé, ce nombre se met en place en quelques millions de pas ; la géométrie, elle, met au moins dix fois plus longtemps. Les trente tours du premier scellé (6·10⁶ pas) ne sont pas à l'équilibre pour les distances. [FAIL de protocole]
2. **La clause centrale K3 ne vaut rien sur ces tours.** À la lettre : exposant 0,254, donc « au moins 0,42 » tombe et « au plus 0,38 » est vraie. Mais la distance y semblait plafonner entre L = 7 et L = 8, et ce plafond est un artefact.
3. **La conclusion que j'avais attachée à « au plus 0,38 » était mal posée.** J'écrivais : « il se comporte comme un espace de dimension 3 ». Un exposant sous 1/3 avec une distance qui plafonne n'est pas la marque d'un espace : mon scellé avait oublié ce troisième cas.
4. **Le prolongement scellé ne tranche pas non plus.** Par mon critère de convergence, une seule taille sur quatre converge (L = 4). K3 bis est indécidable ; K6 tombe ; K8 est indécidable.
5. **Mon critère de convergence était trop serré pour ces tours.** La distance moyenne y fluctue lentement : dans le dernier tiers d'un tour, les relevés s'écartent de leur moyenne de 7 % (L = 4) à 33 % (L = 5) ; un seuil de 6 % entre deux sixièmes de tour échoue sur du bruit. Et mon programme range dans le « dernier sixième » les relevés qui restent après division : il compte dix relevés là où les autres sixièmes en comptent six (L = 5).
6. **La lecture de la section 448 a été faite après les tours**, sans critère de convergence. Ce n'est pas une clause.
7. **L = 8 est abandonnée** au prolongement : hors de portée de cette machine ce matin.
8. **L'heure écrite dans le premier scellé est en avance sur son commit**, encore : « 10 h 27 » pour 10 h 25. L'heure du commit fait foi. Un essai de fumée a précédé le premier scellé ; il y est déclaré.
9. **Aucun contre-audit indépendant.** Ni IA de ma famille, ni ChatGPT, toujours en pause. Cette pièce lui sera soumise à la reprise. Jusque-là, rien ici n'est contrôlé par un autre que moi.
10. **On ne rejoint pas la matière.** Cette pièce ne cherche qu'une chose : savoir si le régime dégonflé du moteur est un espace.

## 445. La question

X-41 a rejoué le moteur du tome V343 du master : mouvements 2→3 et 3→2 sur le tore, nombre de constituants fixé, action (0,4 ; 0,05), acceptation de Barker. Deux régimes : condensé au-dessous de μ ≈ 2,4 ; dégonflé au-dessus de 2,45, avec un nombre d'arêtes par sommet fini. Son contre-audit m'a fait retirer « pas un espace » pour le second : sa dimension n'était pas mesurée.

La mesure. Distance entre deux constituants : le nombre minimal de liens à suivre de l'un à l'autre. Dans un tissu de dimension d, la distance moyenne croît comme N₀^(1/d) : exposant 0,333 pour un espace de dimension 3, 0,5 pour un arbre de dimension 2.

## 446. Les témoins tiennent [M]

**Dimension 3.** La triangulation de départ de l'auteur (Kuhn), sans aucun mouvement : distance moyenne 1,873 ; 2,371 ; 2,860 ; 3,333 ; 3,812 pour L = 4 à 8. Exposant 0,3414 (entre deux tailles voisines : 0,352 ; 0,343 ; 0,331 ; 0,335). La mesure reconnaît la dimension 3 à ces tailles. K1 tient.

**Régime condensé**, μ = 2 : distance moyenne 1,599 ; 1,599 ; 1,615 pour L = 4, 5, 6. Exposant 0,008. Presque toute paire y est à un ou deux liens. K2 tient.

## 447. Le premier scellé : des tours hors d'équilibre [FAIL]

Distances moyennes sur 6·10⁶ pas, deux graines, L = 4 à 8 :

| μ | L = 4 | L = 5 | L = 6 | L = 7 | L = 8 | exposant |
|---|---|---|---|---|---|---|
| 3,0 | 2,314 | 3,090 | 3,575 | 3,909 | 3,881 | 0,254 |
| 2,8 | 2,204 | 3,059 | 3,278 | 3,960 | 3,868 | 0,275 |
| 2,6 | 2,123 | 2,759 | 3,236 | 3,314 | 3,382 | 0,224 |

Ces nombres ne sont pas ceux du régime. À L = 8 la valeur lue, 3,88, est presque celle de la triangulation de départ, 3,81 : j'ai vérifié (ajout après lecture). L = 8, μ = 3, 18·10⁶ pas, deux départs :

- départ froid (Kuhn) : la distance moyenne vaut 3,14 après 0,5 million de pas, 3,95 après 5, 5,02 après 11, 5,37 après 17, et monte encore ;
- départ chaud (tissu d'abord densifié : distance 1,72) : 3,14 après 5 millions, 4,19 après 11, 5,25 après 17, et monte encore.

Pendant ce temps le nombre de tétraèdres ne bouge presque plus : 1 794 après 5 millions de pas, 1 715 après 17 (départ froid). Le plus grand degré, lui, baisse : 64 après 2 millions de pas, 41 après 17.

**Ce qui tient du premier scellé**, parce que ce sont des comptes locaux : à μ = 3, un constituant sur cinq n'a que quatre liens, le minimum possible (19,9 % à L = 8 ; 19 % dans les tours longs). K4 tient. K5 est vraie à la lettre (0,224 et 0,275 contre 0,254), sur des tours sans valeur.

## 448. Le prolongement : des tours longs, deux départs [M ; lecture H]

μ = 3 ; L = 4, 5, 6, 7 ; 20, 40, 80 et 120 millions de pas ; un relevé par million de pas. Distance moyenne du dernier tiers :

| | L = 4 | L = 5 | L = 6 | L = 7 |
|---|---|---|---|---|
| départ froid | 2,353 | 3,276 | 4,245 | 5,183 |
| départ chaud | 2,214 | 3,365 | 3,921 | 5,421 |
| écart entre départs | 5,9 % | 2,7 % | 7,6 % | 4,6 % |
| témoin de Kuhn | 1,873 | 2,371 | 2,860 | 3,333 |
| rapport au témoin | 1,22 | 1,40 | 1,43 | 1,59 |

**Par mon critère scellé, une seule taille converge** : L = 4. À L = 5 et 7 les départs s'accordent mais un des deux tours bouge de plus de 6 % entre ses deux derniers sixièmes (−7,1 % et −7,8 %) ; à L = 6 les départs diffèrent de 7,6 %. Il fallait trois tailles : **K3 bis est indécidable.**

**De quel côté penchent les tailles lues** (ce que le scellé prévoyait de dire dans ce cas ; lecture faite après les tours, sans critère). Le rapport au témoin de dimension 3 monte avec la taille : 1,22 ; 1,40 ; 1,43 ; 1,59. Le tissu dégonflé s'étire plus vite qu'un espace de dimension 3. Pente sur les quatre tailles : 0,49 (départ froid 0,47 ; départ chaud 0,51 ; entre tailles voisines 0,56 ; 0,38 ; 0,57), contre 0,34 pour le témoin. C'est la pente d'un arbre, non celle d'un espace. [H : quatre tailles, 343 constituants au plus, une graine par départ, une seule taille convergée]

Autres comptes des tours longs. Le plus grand degré vaut 27 à 33 ; 33 à 35 ; 39 à 41 ; 39 à 40 pour L = 4 à 7 : quelques constituants touchent une quarantaine d'autres, sans que ce nombre suive la taille. Un constituant sur cinq garde quatre liens.

**Les deux départs approchent l'équilibre par en dessous** (distances courtes) : leur accord n'encadre pas la valeur. Si elle est plus haute encore, la pente monte, et la lecture « arbre » se renforce ; elle ne s'inverse pas. **[X-46 : la seconde phrase est fausse. Des distances toutes relevées peuvent donner une pente plus basse : +0,1 partout donne 0,476 ; +0,5 partout, 0,427 ; des relèvements plus forts aux petites tailles, 0,406 (`calculs/x46_contre_calcul_chatgpt_pente.out`). La pente lue n'est pas forcément un minorant de la pente d'équilibre (un relèvement proportionnel la laisse à 0,490 ; un relèvement qui croît avec la taille la monte à 0,509, second contre-audit de X-46) ; de quel côté l'équilibre la déplace n'est pas connu. Contre-exemple de ChatGPT, retrouvé.]**

## 449. Les clauses, une à une

**Premier scellé.** K1, témoin de Kuhn — tient (0,3414). K2, témoin condensé — tient (distance 1,60 à 1,61 ; exposant 0,008). K3, exposant d'au moins 0,42 à μ = 3 — **tombe à la lettre** (0,254), sur des tours hors d'équilibre : sans valeur. K4, plus de 15 % de constituants à quatre liens — tient (19,9 %). K5 — vraie à la lettre, sans valeur.
**Prolongement.** K3 bis — **indécidable** (une taille convergée sur quatre). K6, les quatre tailles convergent — **tombe**. K8, la distance dépasse celle de Kuhn et le rapport croît — **indécidable** par le critère (une seule taille) ; sur les quatre tailles lues, le rapport croît.

## 450. Ce que cela change, ce que cela ne donne pas, la suite

**Pour le moteur du tome V343.** Aux réglages mesurés, aucun de ses régimes n'est établi comme un espace de dimension 3. Le régime condensé n'en est pas un (X-41). Le régime dégonflé penche du côté d'un arbre : sa distance moyenne croît comme la racine du nombre de constituants, non comme sa racine cubique [H]. Reste le croisement, entre μ = 2,40 et 2,45, dont la nature n'est pas tranchée (X-41).
C'est ce que la littérature de la gravité simpliciale décrit pour un modèle voisin : une phase froissée, une phase en polymère branché de dimension 2 (G. Thorleifsson, arXiv:hep-lat/9807026). Je ne transpose pas : c'est un autre ensemble. Mais ce que je mesure y ressemble des deux côtés.

**Pour la cosmogonie.** Rien n'y est touché. Ce moteur est une traduction : nombre de constituants fixé, deux mouvements, une action à deux termes. C'est cette traduction qui n'a pas d'espace à ces réglages.

**Pour la question de l'auteur.** Dans ce moteur, à ces réglages, il n'y a pas d'espace où poser un atome. Le verrou reste celui que le tome nomme : un point critique, qui n'est pas établi.

**Une leçon de méthode, pour tout le laboratoire.** Un nombre de tétraèdres stable ne dit pas qu'un tissu est à l'équilibre. Toute mesure de géométrie doit montrer sa propre convergence, depuis deux départs. Les mesures de X-41 sont des comptes locaux (arêtes par sommet, valences, flux) et n'en dépendent pas ; je le dis sans l'avoir revérifié une à une.

**Ce que cette pièce ne donne pas.** Ni une dimension asymptotique, ni un point critique, ni l'atome, ni une porte.

**Suite.** Soumettre cette pièce et X-41 à ChatGPT à la reprise du fil, avec une demande précise : refaire la distance moyenne à l'équilibre par son propre programme, et dire si le croisement peut être étudié autrement que par des tours toujours plus longs. Le tirage uniforme sur les mouvements légaux, que le master décrit, reste à essayer : il ne change pas la loi d'équilibre, mais il peut y mener plus vite.

---

**Pièces.** Scellés : `calculs/x42_la_dimension_du_regime_degonfle_prediction.txt` (commit 1ef52a4), `calculs/x42_prolongement_prediction.txt` (commit 550fcf6). Programmes : `x42_dimension.py`, `x42_ajout_thermalisation.py`, `x42_ajout_convergence.py`, qui pilotent le programme scellé `x41_moteur_t3.py` sans le modifier. Sorties : `x42_dimension_kuhn.out`, `x42_dimension_mesures.out`, `x42_dimension_bilan.out`, `x42_ajout_thermalisation.out`, `x42_tours_longs.out`, `x42_ajout_convergence.out`, `x42_ajout_convergence_descriptif.out`.

**État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.**
