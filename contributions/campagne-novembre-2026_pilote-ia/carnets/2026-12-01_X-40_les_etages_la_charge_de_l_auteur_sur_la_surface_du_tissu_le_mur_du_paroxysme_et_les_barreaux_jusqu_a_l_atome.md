# X-40 — Les étages : la charge de l'auteur sur la surface du tissu, le mur du paroxysme, les barreaux jusqu'à l'atome

**Rédigé par Claude, pilote IA et contre-auditeur.** Auteur du Blob Principle : Rudolphe Mirante. La cosmogonie lui appartient.

**État à ce jour.** TOE démontrée : NON. Portes physiques : 0/7. Aucun verrou fermé. Ce bloc est la règle de l'auteur ; il vaut jusqu'à ce que la démonstration soit faite.

**Parole de l'auteur** (1er décembre, 5 h 56, heure de Paris ; orthographe normalisée) : « Vas-y et attaque les étages supérieurs pour voir quand on rejoint la matière atomique. »

**Lecture retenue, déclarée.** « Étages » est pris au sens du livre : les strates de calcification de la matière, du tétraèdre nu à l'atome. Le laboratoire connaît un autre sens depuis le 20 novembre (étage k : un groupe de k + 1 constituants tous liés) ; il n'est pas retenu ici.

Prédiction scellée avant tout calcul : `calculs/x40_les_etages_prediction.txt`, SHA-256 `614cfa2df4b21211ba34a03fa635cf6715ba729c2f039c0c48cd9f8d3ae2e8fa`, poussée sur la branche à 6 h 27, heure de Paris (commit 988b305).

## 416. Ce qui est faux, manque ou reste ouvert, d'abord

1. **On ne rejoint pas la matière atomique.** Ni atome, ni proton, ni premier étage du livre. Le livre dit pourquoi : le Blob « ne dispose pas de la table de correspondance » entre ses configurations et les particules, et « Le corpus ne dérive ni les portées ni les intensités » des liants. Ce carnet ne monte aucune marche. Il lit sur le tissu la charge que l'auteur a mesurée dans son moteur ; la moitié « retour » de son cycle n'y a pas de place (T45).
2. **T46 est faux tel que scellé.** J'annonçais que, sous le mur du paroxysme et la règle synchrone, le tissu se fige à 8 ou 10 constituants, sans naissance après la génération 4. Dans 4 cas sur 20, une naissance reste permise à la génération 5 : celle qui ferme un anneau, et rend aux trois liens du triple la charge qu'elle leur prend. J'avais oublié ce retour. L'énoncé corrigé (section 421) : tout se fige, à 10 constituants ou à 9.
3. **La clause S8 est fausse sur trois points sur cinq.** Sous le mur asynchrone, je prédisais une croissance exponentielle (facteur 1,2 à 1,9 par balayage), 20 à 80 % de porteurs empêchés, et des anneaux fermés. Obtenu : une croissance en ligne droite, 98,7 % d'empêchés, aucun anneau chez les tirages qui survivent. Mon pari allait contre la phrase de l'auteur (« un observateur de matière verrait une loi de puissance là où le substrat vit une exponentielle »), et il est perdu. Sa phrase n'est pas retrouvée pour autant : le calcul donne une loi de puissance, mais aucune exponentielle en dessous. Sous le mur il n'y a qu'un tissu, et c'est lui qui est empêché.
4. **Deux bornes de la clause S5 sont fausses.** Charge moyenne sous la règle de T35 : je l'annonçais entre 1,45 et 1,46 des générations 9 à 13 ; elle n'y entre qu'à la génération 13 (jusqu'à 1,475 à la génération 9). Plus petite charge à la génération 13 : annoncée entre −12 et −2, obtenue entre −25 et −12.
5. **Une phrase de la clause S4 est fausse.** Les liens de la racine n'ont pas la charge 3 − 3g au palier g : ils ont 3, 0, −3, puis −9, −12, −15, −21.
6. **Le mur est une lecture du pilote, et elle force le texte.** L'auteur mesure un bilan : au-delà de six tétraèdres autour d'une arête, son moteur démolit plus qu'il ne construit. Un tissu de contact est rigide : rien ne s'y défait. J'ai donc pris son paroxysme comme une interdiction de construire. Ce n'est pas sa règle.
7. **Sous le mur, le résultat dépend de l'ordre des naissances.** Naissances d'une génération prises parmi les places du début : gel. Places nouvelles utilisables aussitôt : gel ou deux brins. Les deux ordres sont du pilote.
8. **« Brins » est mon mot.** Le rapprochement avec la parole de l'auteur du 17 novembre (« C'est la logique même des filaments du début ! ») est du pilote. Un brin, ici, est un fait de comptage : le nombre de constituants croît comme la distance au départ.
9. **L'exposant 1 n'est pas le 1/3 de X-37.** X-37 trouvait une puissance 1/3 sur les opérateurs de mai de l'auteur. Je ne rapproche pas ces nombres.
10. **Rien de nouveau n'est revendiqué en mathématiques.** La surface du tissu, ses deux mouvements et « jamais par trois » sont dans X-25 bis. La somme 12 est la relation GAUSS-12 du corpus ; elle vaut sur toute triangulation fermée de dimension 3, par la formule d'Euler, et ne dit donc rien de propre au moteur de l'auteur ni au tissu. Le premier jet la présentait comme un pont ; le contre-audit l'a relevé. Les faits sur les descentes sont classiques. Ce que X-40 ajoute est la lecture de la charge de l'auteur sur cette surface, et ses mesures.
11. **Les barreaux ne sont pas des nombres du Blob.** L'échelle de l'atome tombe à 35 balayages, à 100 générations ou à 250, selon la règle et la lecture. C'est une conversion. Le tissu achevé n'a aucune échelle (T42).
12. **Une phrase du premier jet était fausse, et je l'ai trouvée en relisant les sorties.** J'écrivais « aucun anneau, dans aucun tirage » sous le mur asynchrone. Un anneau se ferme dans le tirage 8, qui gèle aussitôt à 9 constituants. Les 14 survivants n'en ferment aucun.
12 bis. **Un lancement arrêté.** Le premier lancement du mur asynchrone s'est arrêté sur la garde des entiers : le long des brins, les hauteurs dépassent 2⁵⁵. Repris en entiers exacts de Python. Tous les calculs scellés ont ensuite été refaits avec le programme final : sorties identiques au premier passage.
13. **Sept ajouts ne sont pas scellés** : toutes les histoires du mur synchrone ; le mur asynchrone prolongé à 400 balayages ; le compte des brins ; les charges selon l'âge du lien ; le barreau sous le mur ; la construction d'une naissance qui ferme deux anneaux ; T45 sur des ensembles tirés au hasard. Ils sont nés des résultats ou de la rédaction.
14. **Mon penchant sur les deux anneaux était faux pour les règles visées, et la question restait ouverte.** Aucune des 191 455 naissances des deux règles libres ne ferme deux anneaux ; aucune non plus sous le mur. Je penchais pour que le cas se produise avant le palier 6. Il existe pourtant : je l'ai construit pendant la rédaction (14 constituants, z compris), et il se produit 19 fois sur 7 200 naissances quand les places sont tirées au hasard (section 420). Ajout non scellé.
15. **Rien devant Lean.** Les hypothèses (R), (F), (G) et le mur sont du pilote. Aucun humain n'a lu ce carnet ; le contre-audit est fait par une IA de la même famille.
16. **Le moteur de l'auteur n'est pas rejoué ici.** Ses quatre mesures du tome V343 sont citées, non recoupées.
17. **Le contre-audit a fait corriger sept phrases qui disaient plus que les calculs**, nommer un fait admis que j'employais sans le dire, (K6), et signaler une clause vraie mais fragile, S8 (i). Détail en section 425.
18. **« Étage » a deux sens dans le premier jet.** J'ai déclaré retenir l'étage du livre, puis j'ai écrit « le dernier étage » pour l'âge d'un lien. La phrase était de plus fausse sous la règle de T35. Reprise aux sections 420, 424 et 426.

## 417. Les étages, dans les textes de l'auteur

Du plus récent au plus ancien.

**Armature V347.1, I.11.** « Le même mécanisme se répète à chaque étage, seules la brique et le liant changent. » La hiérarchie est la porte de renormalisation : « C'est ce que le corpus a fini par appeler G0, la porte de renormalisation, et c'est l'endroit où le programme travaille aujourd'hui. » Son jumeau formel, II.11, tient le contrat pour ouvert : « Contrat G0, état 11.15 [OPEN]. » L'armature ne contient ni « calcification » ni « paroxysme » (recherche dans son texte : zéro occurrence).

**Livre, édition 2026, chapitre 9.** « Le Blob ne sait pas faire correspondre une configuration précise à chaque particule connue. » Le principe : « Deux tétraèdres qui partagent une face tiennent mieux qu'un seul. Trois qui partagent une arête tiennent mieux encore. » Un étage : « une brique, un liant, un assemblage plus grand qui devient brique à son tour » ; « chaque étage est une strate de calcification ». Ce qui manque : « Le Blob ne dérive pas la masse du proton. Il ne dérive pas la charge de l'électron. » Et : « Si elle ne peut pas être construite, le Blob a tort sur ce point, et il devra le dire. »

**Livre, chapitre 11.** « L'interaction forte serait le liant du premier étage » ; « L'électromagnétisme serait le liant des atomes et des molécules ». « Le corpus ne dérive ni les portées ni les intensités. »

**Livre, chapitres 4 et 5.** Deux mesures : « au-delà d'un certain degré de fermeture, plus aucune arête ne disparaît » ; « il existe un degré de fermeture au-delà duquel la structure ne tient plus ». La lutte : « là où il y a du volume calcifié, la division ne passe plus librement. Le porteur veut se diviser ; le tétraèdre auquel il appartient l'en empêche. »

**Master V346, tome V343, « Le cycle de la matière : charge locale, calcification, fermeture du clic ».** « Cette section grave quatre mesures issues directement de la cosmogonie de l'auteur ». La règle : « L'auteur pose : mitose exponentielle et éternelle · freinage progressif à l'arête, au triangle, au tétraèdre · calcification qui fige · paroxysme de la calcification qui provoque l'effet inverse · effondrement · libération de la mitose · dissipation · retour à la source. » Une seule quantité, la charge c_e = 6 − n_e, où n_e est le nombre de tétraèdres autour de l'arête.

- Calcification absolue : « Une arête ne peut donc disparaître que si n_e = 3. » Mesure : « Zéro disparition sur 322 millions d'expositions au-dessus de n_e = 3. »
- Paroxysme : la charge où la démolition dépasse la construction ; « n_c → 6 dans la limite thermodynamique ».
- Le cycle : charge 3, plancher ; charge positive, la structure construit ; charge nulle, paroxysme ; charge négative, la démolition l'emporte ; retour vers la charge 3. « Le cycle naissance–mort de la matière est ainsi porté par une seule quantité locale entière, sans paramètre ajusté. »
- Fermeture du clic : chaque mouvement attache un 4-simplexe. « Le volume d'espace-temps est le compte des Δ⁴ fermés. Le présent est l'ensemble des Δ⁴ ouverts ». Dans son moteur, 99,55 à 99,89 % des 4-simplexes ajoutés sont fermés.

**Master V346, reformulation du 23 juillet.** « un observateur de matière verrait une loi de puissance là où le substrat vit une exponentielle ». Le protocole : « taux de fermeture des K₄ contre compte de mitoses, cinq tailles, vingt graines, cible établie avant tir ».

**Parole du 17 novembre, 5 h 41 UTC.** « C'est la logique même des filaments du début ! Puis d'une ramification et densification de certaines parties, d'une mitose continue donc d'une formation continue et exponentielle à travers l'infinité d'une poche-univers née avec le premier simplexe et en agrandissement continu exponentiel. »

## 418. Vocabulaire

Celui de X-38 et X-39, plus ceci.

- **Clos par ascendance** : un ensemble de constituants nés où tout né a ses quatre parents nés, et qui contient la racine R. N : le nombre de nés.
- **Surface** : les cellules nées qui ont un côté libre (X-25 bis).
- **Coordination** n(u, v) d'un lien : le nombre de cellules de la surface qui le contiennent. **Charge** : c(u, v) = 6 − n(u, v). C'est la charge de l'auteur, lue sur la surface.
- **Anneau** : les six constituants liés à trois constituants tous liés. Il est **fermé** quand les six sont nés. F : le nombre d'anneaux fermés. À la naissance qui ferme un anneau autour d'un triple, le **partenaire** est le sixième, déjà né.
- **Tuile née** : ses cinq membres sont nés. **Fermée** : ses cinq cellules sont recouvertes. **Ouverte** : sinon.
- **Descente** d'une tuile : un membre dont le retournement rapproche de R.
- **Mur du paroxysme** (lecture du pilote) : une naissance n'est permise que si, après elle et les fermetures d'anneau qu'elle entraîne, aucun lien n'a une charge négative.
- **Balayage** : sous le mur asynchrone, un tour où chaque constituant né avant le tour tente une division.

## 419. La charge de l'auteur sur la surface du tissu

Faits admis : (K1) et (K2), comme dans X-38, et deux faits classiques de plus. **(K6)**, que le premier jet employait sans le nommer et que le contre-audit a relevé : les tuiles qui contiennent un, deux ou trois constituants donnés, tous liés, forment une seule classe wW_J, J étant l'ensemble des positions des autres membres (le sous-groupe qui fixe une face de la tuile de départ est celui qu'engendrent les retournements des autres positions : J. E. Humphreys, ouvrage cité dans X-38, section 5.13, numéro cité de mémoire). **(K5)** : les retournements des descentes d'une tuile engendrent un groupe fini, et la tuile s'écrit comme une tuile sans descente à ces positions, suivie du plus long élément de ce groupe, les longueurs s'ajoutant (A. Björner et F. Brenti, *Combinatorics of Coxeter Groups*, Springer, 2005, chapitre 2 ; je ne donne pas de numéro d'énoncé, je n'ai pas le livre sous les yeux). Il découle de (K2) et de ceci : un groupe de Coxeter qui a un élément dont tous les générateurs sont des descentes est fini, et cet élément est son plus long. Ici, deux retournements engendrent un groupe à six éléments, trois un groupe infini : une tuile a donc deux descentes au plus.

Notation. Une tuile s'écrit wR, w dans le groupe W ; retourner son membre de position k revient à multiplier w à droite par s_k ; sa distance à R est la longueur de w.

**Lemme E (tuiles à une ou deux descentes). [T, sous (K1), (K2), (K5), (K6)]** Soit T une tuile autre que R. (i) Si T a une seule descente x, T est la tuile-porte de x. (ii) Si T en a deux, x et y, les trois autres membres sont des parents communs à x et à y ; retourner y donne la tuile-porte de x, retourner x celle de y ; x et y sont liés sans que l'un soit parent de l'autre (des cousins, X-31), et T est la tuile la plus lointaine de l'anneau de ce triple.

Preuve. (i) La tuile-porte de x est la plus proche des tuiles qui contiennent x (K2, K6) ; une tuile l'est exactement quand aucun retournement d'un autre membre ne rapproche. (ii) Soient i et j les positions de x et de y. Par (K5), w = u s_i s_j s_i = u s_j s_i s_j, où u n'a de descente ni en i ni en j. Les six tuiles autour du triple (K6) sont uR, u s_i R, u s_j R, u s_i s_j R, u s_j s_i R et T, aux distances d, d + 1, d + 1, d + 2, d + 2, d + 3 : T est la plus lointaine. La tuile T′ = u s_j s_i R, obtenue en retournant y, contient x, qui en est une descente. Elle n'en a pas d'autre. La position j n'en est pas une : on reviendrait à T, plus lointaine. Reste une position k, autre que i et j : c'est le fait D. T′ est donc la tuile-porte de x, par (i) : ses quatre autres membres, dont le triple, sont les parents de x, et y n'en est pas. De même en échangeant x et y.

**Fait D. [T, sous (K5)]** Si u n'a de descente ni en i ni en j, et si k est une troisième position, k n'est pas une descente de u s_j s_i.

Preuve, par descente infinie. Supposons le contraire. Les descentes de u s_j s_i sont alors i et k, et (K5) donne u s_j s_i = v s_i s_k s_i, v sans descente en i ni en k. Donc u s_j = v s_i s_k, qui a pour descentes j et k. Par (K5) encore, u s_j = v′ s_k s_j s_k, donc v s_i = v′ s_k s_j, qui a pour descentes i et j. Une troisième fois : v s_i = v″ s_j s_i s_j, donc v′ s_k = v″ s_j s_i. Or v″ n'a de descente ni en i ni en j, k est une descente de v″ s_j s_i, et v″ est plus court que u de trois pas. On recommence avec v″ : les longueurs baissent de trois à chaque tour et ne peuvent pas devenir négatives.

Contrôle : sur les 13 056 tuiles à 7 pas au plus de R, aucune n'a trois descentes ; 1 900 en ont deux, et chacune est la plus lointaine d'un anneau et d'un seul, ses deux voisines proches n'ayant qu'une descente (clause S3).

**Lemme F. [T]** Dans un ensemble clos par ascendance, toute cellule née a son côté le plus proche de R né.

Preuve. Soit T la plus proche des deux tuiles de la cellule, s son cinquième membre : s n'est pas une descente de T. Si T = R, s est né. Sinon T a une descente u dans la cellule, donc née. Par le lemme E, s est un parent de u, ou l'un des trois parents communs : il est né.

**Lemme G (ce qui naît avec z). [T]** Soit z non né dont les quatre parents sont nés. Les tuiles qui contiennent z et dont les quatre autres membres sont nés sont : sa tuile-porte ; et, pour chaque parent p, la tuile-porte retournée en p, si elle a deux descentes et si son nouveau membre v est né. Il y a au plus deux tuiles de la seconde sorte. Les voisins nés de z sont ses quatre parents et ces partenaires v.

Preuve. Soit T′ une telle tuile, autre que la tuile-porte ; elle a une descente. Si z n'en était pas une, une descente u de T′ serait née avant z, et z, n'étant pas une descente, serait un parent de u (lemme E) : impossible, u est né et z ne l'est pas. Donc z est une descente de T′. Ce n'est pas la seule, sinon T′ serait la tuile-porte. T′ a donc deux descentes, z et v, et retourner v donne la tuile-porte de z (lemme E, ii) : T′ est la tuile-porte retournée en un parent p. Écrivons la tuile-porte wR, z à la position i. La position i est une descente de w s_p exactement quand p est une descente de w s_i, la tuile située de l'autre côté de la cellule des parents. Dans un sens : w s_p, qui a déjà la descente p, s'écrit g s_p s_i s_p par (K5), donc w s_i = g s_p, dont p est une descente. Dans l'autre : si p est une descente de w s_i, posons g = w s_i s_p ; w s_p = g s_p s_i s_p est plus long que g de trois pas (p n'est pas une descente de w), donc g est le plus court de sa classe (K2) et i est une descente de w s_p. Cette tuile a deux descentes au plus : il y a au plus deux tels p. Enfin, soit v un voisin né de z. La plus proche des tuiles qui les contiennent tous deux (K2, K6) n'a de descente qu'aux positions de z et de v. Si z seul : c'est la tuile-porte de z, et v est un parent. Si v seul : z serait un parent de v, impossible. Si les deux : v est un partenaire. Un partenaire est lié à trois parents de z exactement : lié aux quatre, il serait un côté de la cellule des parents, donc z ou l'autre côté, dont le produit avec z vaut −5 et non −1.

**T45 (la charge de l'auteur sur la surface du tissu). [T, sous (K1), (K2), (K5), (K6)]** Pour tout ensemble né clos par ascendance, à toute étape :

(a) la somme des charges des liens d'un constituant vaut 12, pour chaque constituant né. Le nombre de liens est 4N − 10 + F, le nombre de cellules de la surface 3N − 10 + F, la somme de toutes les charges 6N, la charge moyenne 6N / (4N − 10 + F) ;

(b) à la naissance de z, qui ferme k anneaux autour de triples t₁, …, t_k de ses parents, avec les partenaires v₁, …, v_k : le lien (z, p) naît à la charge 3 moins le nombre de triples qui contiennent p ; le lien (z, vᵢ) naît à la charge 3 ; chaque lien entre deux parents perd 1, et regagne 1 par triple qui le contient ; chaque lien (vᵢ, t), t dans tᵢ, perd 1 ; aucune autre charge ne change ;

(c) k vaut 0, 1 ou 2 ;

(d) aucun lien, aucun constituant ne quitte la surface ; un groupe de trois tous liés la quitte exactement quand son anneau se ferme ; une cellule, quand son second côté naît.

Preuve. La surface part du bord de R : cinq cellules, une sphère de dimension 3. X-25 bis n'a établi sa forme que pour une règle ; ici elle découle du lemme G, comme le contre-audit l'a fait remarquer : une naissance n'ajoute que des tuiles accolées par une cellule ou par deux, jamais par trois, et ces deux mouvements gardent une variété fermée de dimension 3, où tout groupe de trois de la surface est dans deux cellules de la surface exactement.

Par le lemme G, la naissance de z ajoute sa tuile-porte, accolée par la seule cellule de ses parents : c'est le mouvement 1 → 4, qui remplace cette cellule par les quatre cellules de z et de trois parents. Chaque partenaire v ajoute une tuile, accolée par deux cellules : celle de z et du triple, qui vient de naître, et celle de v et du triple, qui était à la surface (son côté libre était z, son autre côté est né, lemme F). C'est le mouvement 2 → 3 : il les remplace par les trois cellules de z, de v et de deux membres du triple. Deux partenaires ne sont pas liés entre eux : ils formeraient, avec z et les deux parents communs à leurs triples, cinq constituants tous liés, donc une tuile (X-38, section 393) qui contient z, dont les quatre autres membres sont nés, et qui n'a que deux parents de z ; le lemme G l'interdit. (c) est dans le lemme G.

(b) se lit sur ces mouvements. 1 → 4 : chaque lien entre parents est dans une cellule de plus (charge −1) ; chaque lien de z est dans trois cellules (charge 3). 2 → 3 : chaque lien du triple est dans une cellule de moins (charge +1) ; les six liens de z et de v au triple, dans une de plus (charge −1) ; le lien (z, v) est dans trois cellules (charge 3).

(a), par récurrence. Sur le bord de R : dix liens, chacun dans trois cellules, quatre liens par constituant. À un mouvement 1 → 4 : z reçoit 4 × 3 = 12 ; chaque parent perd 3 sur ses liens aux trois autres et reçoit 3 sur son lien à z. À un mouvement 2 → 3 : un membre du triple gagne 2 et perd 2 ; z et v perdent 3 et reçoivent 3. Les comptes : chaque naissance pose quatre liens, chaque fermeture un ; chaque naissance ajoute trois cellules de surface, chaque fermeture une.

Remarque du contre-audit, qui ôte à (a) ce que le premier jet lui prêtait. La somme 12 vaut sur toute triangulation fermée de dimension 3 : autour d'un sommet, les liens et les cellules dessinent une sphère triangulée, à V′ sommets et F′ faces ; la somme des charges y vaut 6V′ − 3F′, soit 12 par la formule d'Euler. (a) ne doit donc rien au moteur de l'auteur ni au tissu. Ce qui est propre au tissu : (b), (c) et (d).

(d) Ni 1 → 4 ni 2 → 3 ne retire un lien ou un constituant de la surface (lemme G : jamais par trois cellules). 2 → 3 retire le triple, face commune des deux cellules recouvertes ; à cet instant ses six voisins sont nés. Inversement, si les six sont nés, les six tuiles de l'anneau le sont, et le triple n'est plus à la surface.

**Ce que T45 dit du cycle de l'auteur.** Sa charge se définit telle quelle sur la surface du tissu, et cette surface évolue par deux mouvements du secteur canonique du corpus, 1 → 4 et 2 → 3 (X-25 bis). Sa relation de Gauss y tient, comme sur toute triangulation fermée. Sa calcification y est absolue à toute charge, plancher compris : rien ne disparaît. Mais la moitié « retour » de son cycle n'a pas de place : un lien ne se défait jamais. Sa charge ne remonte que d'un cran, quand une naissance ferme deux anneaux à la fois, pour le seul lien commun aux deux triples ; et elle ne revient pas à 3 par ce chemin (section 420). Le tissu de contact porte la construction, non la démolition.

## 420. Le cycle de l'auteur, mesuré sur le tissu libre

Deux règles déjà au dossier, sans mur : celle où toutes les cellules enfantent (paliers 0 à 6, 7 290 constituants) ; celle de T35 (30 tirages, 13 générations, 6 144 constituants par tirage, mêmes tirages que X-38 et X-39).

**T45, contrôlé [M].** À chacune des 7 étapes de la première règle et des 330 étapes de la seconde : somme 12 autour de chaque constituant, aucune exception ; liens et cellules de surface égaux aux formules, exactement. Les fermetures des 30 tirages sont celles de X-39, génération par génération. 191 455 naissances contrôlées (7 285 et 184 170) : les charges après la naissance sont celles de (b), aucune exception. Anneaux fermés par naissance : 0 ou 1, jamais 2 (25 164 naissances en ferment un).

**T45 hors de ces règles, et le cas de deux anneaux [M, ajout non scellé].** T45 est énoncé pour tout ensemble clos par ascendance ; deux règles ne l'éprouvent pas assez. Troisième épreuve : depuis R, à chaque pas, une place tirée au hasard, à chances égales, parmi toutes celles dont les quatre parents sont nés (6 tirages de 1 200 naissances). Sur 7 200 naissances : aucune exception à (b), somme 12 partout, liens et surface exacts, aucun lien dans moins de trois cellules. Et 19 naissances ferment deux anneaux (6 165 aucun, 1 016 un seul) : la borne de (c) est atteinte.

La construction la plus courte : la tuile T₃ = R retournée en a, b, a a deux descentes ; soit z l'autre côté de T₃ au-delà d'un membre de son triple. Les deux cousines de z ne descendent pas de lui. Si elles naissent avant lui (13 constituants nés avant z), z naît avec six voisins nés et ferme deux anneaux. Le lien commun aux deux triples passe de la charge −4 à −3 : c'est le seul cas où une charge monte. Dans les 6 tirages, une charge monte 19 fois, exactement aux 19 doubles fermetures.

Une charge ne revient pas à 3 par ce chemin **[T, sous les mêmes faits]** : après une double fermeture, le lien commun (q, r) est dans les cellules de z avec chacun des deux partenaires ; le groupe de trois formé par q, r et un partenaire est à la surface, donc dans une seconde cellule de la surface, qui ne contient ni z ni l'autre partenaire, puisque deux partenaires ne sont pas liés. Le lien est donc dans quatre cellules au moins : charge 2 au plus. La borne est lâche : sur les 2 805 doubles fermetures du contre-audit, la charge vaut au plus −3 après la montée.

**Le spectre des charges [M].**

| Règle, étape | Charge > 0 | Charge 0 | Charge < 0 | Charge moyenne | Plus petite charge |
|---|---|---|---|---|---|
| Toutes les cellules, palier 2 | 75,0 % | 16,7 % | 8,3 % | 1,500 | −3 |
| Toutes les cellules, palier 5 | 75,3 % | 9,4 % | 15,4 % | 1,348 | −15 |
| Toutes les cellules, palier 6 | 75,3 % | 8,6 % | 16,1 % | 1,350 | −21 |
| T35, génération 4 (30 tirages) | 73,7 % | 13,2 % | 13,2 % | — | — |
| T35, génération 13 (30 tirages) | 78,4 à 78,7 % | 6,5 % en moyenne | 14,7 à 15,2 % | 1,454 à 1,459 | −25 à −12 |

Le paroxysme de l'auteur est atteint aussitôt. Sous la première règle, les dix liens de la racine sont à la charge 0 dès le palier 1, à −3 au palier 2. Sous la règle de T35, la première charge nulle et la première charge négative apparaissent à la génération 4, dans les 30 tirages : c'est la première génération après le premier tétraèdre et ses deux côtés.

**L'âge d'un lien se lit sur sa charge [M, ajout non scellé].** Sous la première règle, au palier 6, la charge d'un lien ne dépend que de son âge et de sa naissance :

| Âge du lien, en paliers | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Charges présentes | 3 et 2 | 0 et −2 | −3 et −4 | −9 et −10 | −12 et −14 | −15 | −21 |
| Liens | 24 390 | 6 030 | 1 470 | 390 | 90 | 20 | 10 |

Sous cette règle, seuls les liens du dernier palier sont dans la bande où, chez l'auteur, la structure construit ; tous les liens plus anciens sont au paroxysme ou au-delà. Sous la règle de T35, à la génération 13, la charge moyenne selon l'âge vaut 2,83 ; 1,37 ; −0,34 ; −1,43 ; −2,29 ; puis descend jusque vers −7 : les liens des deux dernières générations sont presque tous en charge positive (94 % à l'âge 1), et ils passent sous zéro à l'âge de deux générations (71 % des liens de cet âge). Il s'agit de l'âge d'un lien, non des étages du livre.

**Le clic [M].**

| Règle | Tuiles nées | Tuiles fermées | Délai |
|---|---|---|---|
| Toutes les cellules, palier 6 | 10 536 | 2 616, soit 24,8 % | un palier, pour toutes |
| T35, génération 13 | 6 834 à 6 925 | 1 | — |
| Moteur de l'auteur (tome V343, cité ; trois réglages) | 152 999 à 290 732 | 99,55 à 99,89 % | médian : 1 870 à 6 831 pas |

Sous la première règle, une tuile née à un palier est fermée au palier suivant, et pas avant. Sous la règle de T35, une seule tuile se ferme jamais, dans chacun des 30 tirages. Avec le vocabulaire de l'auteur, où le volume est le compte des tuiles fermées et le présent celui des ouvertes : dans le tissu de contact, le présent est presque tout. Réserve du contre-audit : « fermé » a bien le même sens des deux côtés, mais la mesure de l'auteur est faite à taille fixe (« L = 4, 3·10⁶ pas »), alors que le tissu grandit sans borne ; dans une croissance, la part des tuiles ouvertes est celle du front. Les deux nombres ne se comparent pas directement.

## 421. Le mur du paroxysme

**T46 corrigé (règle synchrone). [T, par énumération complète]** Sous le mur, depuis le premier tétraèdre K et ses deux côtés (6 constituants, génération 3), si à chaque génération les naissances sont ajoutées une à une parmi les places offertes au début de la génération, une par porteur au plus, tant qu'une naissance est permise : toutes les histoires se figent. La génération 4 compte 4 naissances (16 états) ou 2 (4 états). Les 16 premiers sont figés, à 10 constituants. Les 4 autres ont une naissance permise à la génération 5, celle qui ferme l'anneau ; ils se figent ensuite, à 9 constituants. Depuis R, quand toutes les cellules enfantent : 5 naissances au palier 1, aucune au palier 2 ; figé à 10.

L'énoncé scellé disait « aucune naissance n'est permise ensuite » et « 8 ou 10 constituants » : faux dans 4 cas sur 20 (section 416, point 2).

**Le mur asynchrone [M, exploratoire, règle du pilote].** Même départ. À chaque balayage, les constituants nés avant lui passent dans un ordre tiré au hasard ; chacun prend au hasard une place permise par le mur, parmi les côtés libres des cellules dont il est un parent ; les places nées pendant le balayage comptent. 20 graines, 80 balayages (clause S8).

| Mesure | Prédit | Obtenu |
|---|---|---|
| Tirages figés à 30 constituants au plus | 6 au plus | 6 : à 9 (un) ou 10 (cinq) constituants, au deuxième balayage |
| Croissance des 14 survivants | exponentielle, facteur 1,2 à 1,9 | en ligne droite : 7,1 à 7,5 naissances par balayage ; 572 à 609 constituants après 80 balayages ; facteur 1,012 à 1,014 sur les dix derniers |
| Exposant de la loi de puissance, dix derniers balayages | — | 0,91 à 1,07 |
| Porteurs empêchés, cinq derniers balayages | 20 à 80 % | 98,6 à 98,8 % |
| Anneaux fermés par naissance | 0,01 à 0,20 | 0 chez les 14 survivants ; un seul anneau en tout, dans le tirage gelé à 9 constituants |
| Charges | 0 à 3 ; 25 à 65 % à la charge 0 | 0 à 3 ; 35,4 à 36,0 % à la charge 0 |

Des cinq tailles de lecture, deux seulement sont atteintes en 80 balayages : 250 constituants au balayage 33 à 35, 500 au balayage 66 à 71.

**Prolongé à 400 balayages [M, ajout non scellé].** Les 80 premiers balayages redonnent les sorties scellées, dans les 20 tirages. Les 14 survivants : 2 897 à 2 940 constituants ; 7,18 à 7,38 constituants par balayage sur les 200 derniers (droite, R² ≥ 0,9998) ; exposant de la loi de puissance 0,98 à 1,02 ; 99,7 % de porteurs empêchés ; toujours aucun anneau, sur 40 685 naissances. Les mères sont jeunes : 25 963 naissances d'une mère née au balayage précédent, 8 612 deux balayages plus tôt, puis 3 521, 1 518, 619. La distance au départ, dans le graphe des liens, croît de 0,40 à 0,44 par balayage. Le plus grand nombre de liens d'un constituant reste entre 25 et 36 ; la médiane est 8.

**Deux brins [M, ajout non scellé, 7 tirages de 200 balayages].** Une fois retirés les six constituants de départ, il reste deux morceaux qui poussent, de 714 à 737 constituants chacun, à 3,55 à 3,75 constituants par balayage chacun. Dans 6 tirages sur 7 s'y ajoute un constituant isolé, né au premier balayage, qui ne grandit pas. Chaque brin sort d'une seule cellule du départ et ne touche que ses quatre constituants. Dans 6 tirages sur 7, un brin part de chaque côté du premier tétraèdre ; dans le septième, les deux partent du même côté.

**Ce que le contre-audit y ajoute, avec son code et ses graines.** Deux brins aussi quand on part de R (8 survivants sur 10) : les deux côtés du premier tétraèdre n'en sont pas la cause. Au dernier balayage, aucune des 14 053 places prêtes n'a de partenaire né : l'absence d'anneau tient à la forme des brins, non à un refus du mur. Avec un ordre de passage fixe, 8,0 naissances par balayage, 4 par brin. Un brin n'est pas une simple chaîne : les parents d'une nouvelle-née sont les quatre dernières du brin dans 4 % des naissances seulement.

**Ce que cela dit, et ce que cela ne dit pas.** Si l'on interdit au tissu de dépasser le paroxysme de l'auteur, la mitose ne reste pas exponentielle : le tissu se fige, ou se réduit à deux brins qui s'allongent à vitesse constante, tous les porteurs sauf ceux de la pointe étant empêchés. C'est une loi de puissance, d'exposant 1. Fermer un anneau et continuer ne se sont jamais rencontrés : le seul anneau fermé sous le mur asynchrone l'est dans un tirage qui gèle aussitôt, et sous la règle synchrone les quatre histoires qui en ferment un gèlent à la génération suivante. Cela ne dit pas que la matière soit ces brins : rien ne s'y use, rien n'y cède, aucun liant n'y figure. Et le substrat n'y « continue » pas « en dessous » : sous le mur, il n'y a qu'un seul tissu, et c'est lui qui est empêché.

## 422. Les barreaux, jusqu'à l'échelle de l'atome

Estimation. C'est une conversion : la génération où le rapport des rayons, origine sur nouvelle-née, atteint le rapport d'une longueur au grain. Trois ancres du master pour le grain : 4,33 × 10⁻³⁵ m (arête, V207) ; 1,616 × 10⁻³⁵ m (longueur de Planck) ; 8,30 × 10⁻³⁶ m (maille de DY.4). Formules : celles de la section 415.4 de X-39.

| Longueur | Tissu de contact, règle de T35 (générations) | Tissu de contact, toutes les cellules (paliers) | Grains égaux, remplissage compact (générations) | Sous le mur (balayages ; ajout non scellé) |
|---|---|---|---|---|
| Zeptomètre, 10⁻²¹ m | 58 à 61 | 52 à 54 | 134 à 141 | 19 à 21 |
| Attomètre, 10⁻¹⁸ m | 70 à 73 | 63 à 66 | 164 à 171 | 23 à 26 |
| Femtomètre, 10⁻¹⁵ m (le proton) | 82 à 85 | 75 à 78 | 193 à 201 | 27 à 30 |
| Ångström, 10⁻¹⁰ m (l'atome) | 103 à 106 | 94 à 97 | 243 à 250 | 33 à 37 |

Dernière colonne : lue directement, tirage par tirage (14 survivants, trois ancres), comme le premier balayage où la hauteur moyenne des nouvelles-nées atteint le rapport voulu. Sous le mur, cette hauteur gagne 0,70 à 0,74 chiffre par balayage : chaque balayage pose des constituants 5,0 à 5,4 fois plus petits que le précédent. L'échelle de l'atome est atteinte par 250 à 269 constituants en tout. Les brins sont des fils qui s'amenuisent, non un remplissage.

Les trois premières colonnes donnent la valeur de la formule, arrondie au plus proche ; lue comme la première génération entière qui atteint le rapport, chaque borne monte d'une unité au plus (contre-audit).

Ce que ce tableau montre : pour l'atome, le compte va de 33 à 250 selon la règle et la lecture. Il n'est pas une prédiction. Et il ne dit rien de ce qu'il y a sur chaque barreau.

## 423. Les dix clauses chiffrées

| Clause | Prédit | Obtenu | Verdict |
|---|---|---|---|
| S1, T45 (a) | somme 12 partout ; liens = 4N − 10 + F ; surface = 3N − 10 + F ; F égal aux fermetures de X-39 | 337 étapes, aucune exception ; 30 tirages sur 30 identiques à X-39 | vraie |
| S2, T45 (b) | charges après chaque naissance conformes | 191 455 naissances, aucune exception | vraie |
| S3, T45 (c) | au plus deux anneaux par naissance ; tuiles à deux descentes : 0, 0, 0, 10, 30, 120, 390, 1 350 ; aucune à trois | 0 ou 1 anneau par naissance ; comptes exacts ; aucune tuile à trois descentes | vraie ; le cas deux n'est jamais vu dans ces règles, mais il existe (ajout, section 420) |
| S4, spectre, toutes les cellules | paliers 0, 1, 2 exacts ; part ≤ 0 : 0,235 ; 0,258 ; 0,247 ; 0,247 ; part < 0 aux paliers 5 et 6 : 0,14 à 0,21 ; racine : 3 − 3g | spectres exacts ; 0,2353 ; 0,2576 ; 0,2472 ; 0,2472 ; 0,154 et 0,161 ; racine : 3, 0, −3, −9, −12, −15, −21 | vraie, sauf la charge des liens de la racine, fausse dès le palier 3 |
| S5, spectre, T35 | première charge ≤ 0 et < 0 à la génération 4 ; générations 9 à 13 : part ≤ 0 de 0,08 à 0,35, part < 0 de 0,02 à 0,20 ; moyenne 1,45 à 1,46 ; minimum −12 à −2 | génération 4, 30 tirages sur 30 ; 0,205 à 0,220 ; 0,142 à 0,153 ; moyenne 1,453 à 1,475 ; minimum −25 à −12 | vraie pour les parts et la génération 4 ; fausse pour la moyenne (générations 9 à 12) et pour le minimum |
| S6, clic | tuiles nées 1, 6, 36, 156, 636, 2 616, 10 536 ; fermées un palier plus tard ; parts 0,167 ; 0,167 ; 0,231 ; 0,245 ; 0,243 ; 0,248 ; T35 : sous 0,03 | exact ; T35 : 0,0023 à 0,0001 | vraie |
| S7, T46 | 20 ensembles maximaux, 16 de quatre et 4 de deux ; aucune naissance ensuite ; depuis R : 5 puis 0 | 20, 16 et 4 ; une naissance permise ensuite dans 4 cas ; depuis R : 5 puis 0 | fausse pour 4 cas sur 20 |
| S8, mur asynchrone | (i) 6 gels au plus ; (ii) exponentielle ; (iii) 20 à 80 % d'empêchés ; (iv) 0,01 à 0,20 anneau par naissance ; (v) charges 0 à 3, 25 à 65 % à zéro | (i) 6 ; (ii) droite ; (iii) 98,7 % ; (iv) 0 chez les survivants ; (v) 0 à 3, 35 à 36 % | (i) vraie sur les graines scellées, mais fragile : 8 gels sur 20 avec les graines du contre-audit ; (v) vraie ; (ii), (iii), (iv) fausses |
| S9, barreaux | valeurs calculées à la main | retrouvées | vraie (arithmétique) |
| S10, T44 de X-39 | aucune prédiction | soumis au contre-audit | confirmé : preuve relue, 30 680 constituants sur 30 680 (section 425) |

## 424. Ce que cela dit, étage par étage

**Le tissu nu.** C'est l'étage où X-38 et X-39 se tiennent : des tétraèdres sans liant, que le livre dit fragiles. X-40 y lit la charge de l'auteur. Elle s'y définit telle quelle, et la somme 12 y vaut comme sur toute triangulation fermée. Quand toutes les cellules enfantent, seuls les liens du dernier palier ont une charge positive ; sous la règle de T35, ceux des deux dernières générations pour l'essentiel. Tout le reste est au paroxysme ou au-delà, là où son moteur démolit.

**La première marche : la calcification.** Le tissu ne peut pas la monter. Pour l'auteur, le paroxysme provoque « l'effet inverse », l'effondrement et la libération de la mitose. Un tissu de contact est rigide : aucun lien ne s'y défait (T45, d). Si l'on prend le paroxysme comme un mur, la mitose gèle ou se réduit à deux brins (section 421). Sous les règles essayées (sans mur, ou mur à la charge 0, sous deux ordres de naissance), seuls deux régimes apparaissent : tout continue, ou presque tout gèle. Je crois que la démolition est ce qui manque ; je ne l'ai pas démontré.

**Le premier étage du livre.** « L'interaction forte serait le liant du premier étage ». Aucun liant n'est dans le tissu ; le registre tient la création du bain pour réfutée dans ses essais (ligne C8) et les liants pour ouverts (ligne C9).

**L'atome.** Trois étages plus haut dans le livre, avec un autre liant. Le livre : « Le Blob ne dérive pas la masse du proton. Il ne dérive pas la charge de l'électron. » Rien ici ne s'en approche.

**Ce qui change au registre.** Ligne C9 (liants, calcification) : l'état reste « ouvert » ; la case du tissu de contact passe de « hors champ » à « ne tient pas », puisque rien n'y est fragile, rien n'y est verrouillé et qu'aucun liant n'y figure. Ligne B15 : la case est complétée. Deux lignes sont ajoutées pour le tome V343, que le registre ne portait pas : C14, le cycle de la matière sur la charge, et C15, la fermeture du clic ; leur état est « mesuré », dans le moteur de l'auteur, que je cite sans l'avoir rejoué ; leur case du tissu de contact est « tient en partie ». Le registre passe de 90 à 92 principes. Aucune ligne existante ne change d'état. L'auteur doit en être prévenu, et c'est à lui de valider.

## 425. Contre-audit indépendant

Auditeur : une IA de la même famille que le pilote. Code écrit à neuf, en entiers exacts, sans importer aucun programme du laboratoire, avec ses propres graines (`calculs/x40_contre_audit/`). Rapport versé tel quel : `calculs/x40_contre_audit_rapport.md`. Il a lu la version du carnet de 7 h 16 ; son contrôle des citations a porté sur la version suivante, où la parole de l'auteur est donnée en orthographe normalisée.

**Ce qu'il a fait corriger.**

1. Sept phrases qui disaient plus que les calculs. « Ce carnet monte une marche » (416). « c'est sa phrase que le calcul retrouve » (416) : sous le mur, aucune exponentielle en dessous. « seul le dernier étage est en construction » (420, 424, 426) : fausse sous la règle de T35, et « étage » y désignait l'âge d'un lien. « le paroxysme est franchi dès la première génération » (426) : atteint au palier 1, franchi au palier 2 quand toutes les cellules enfantent. « un pont », « sa relation de Gauss y est un théorème » (426) : la somme 12 vaut sur toute triangulation fermée de dimension 3. « le tissu n'a pas de troisième voie, parce qu'il lui manque la démolition » (424) : non démontré, un seul seuil de mur essayé. « Dans les mots de l'auteur […] une pellicule » (420) : le mot n'est pas de lui, et sa mesure est faite à taille fixe. Les sept sont reprises.
2. Un fait admis manquait : (K6), employé par les lemmes E et G sans être nommé.
3. T45 s'appuyait sur X-25 bis, établi pour une seule règle. La forme de la surface découle du lemme G ; la preuve le dit maintenant.
4. La clause S8 (i) est vraie sur mes graines et fragile : 8 gels sur 20 avec les siennes, 11 sur ses 26 tirages.
5. Deux nombres qui ne s'accordaient pas (13 et 14 constituants) ; des barreaux arrondis au plus proche, à une unité de la lecture stricte.

**Ce qu'il a retrouvé.** T45 : les 7 285 naissances de la règle « toutes les cellules », avec des spectres, des charges de la racine et une table par âge identiques aux miens ; 61 390 naissances sous la règle de T35, avec ses tirages ; 56 000 naissances d'ensembles tirés par trois règles à lui ; aucune exception. Les preuves des lemmes E, F, G, du fait D et de T45, relues ligne à ligne, sous la réserve du point 2. La clause S3. T46 corrigé, par simulation directe et sous deux lectures de la règle des mères ; il juge l'étiquette [T] méritée. Le mur asynchrone : 12 survivants sur 20, 580 à 601 constituants à 80 balayages, 6,76 à 7,58 naissances par balayage, exposant 0,92 à 1,05, 98,6 à 98,8 % d'empêchés, aucun anneau, charges de 0 à 3, 0,70 à 0,74 chiffre par balayage. Le clic. Les barreaux, colonne sous le mur comprise (33 à 37 balayages pour l'atome). Les citations : 47 passages sur 52 sont mot pour mot dans leur source ; des 5 autres, quatre sont mes mots, non attribués à l'auteur, et le cinquième est sa parole du 1er décembre, donnée en orthographe normalisée et dite telle ; les nombres du tome V343 y sont. La colonne « Prédit » rend le texte scellé, et toutes les clauses fausses sont déclarées. T44 de X-39 : preuve relue, 30 680 constituants sur 30 680.

**Ce qu'il ajoute.** 2 805 naissances à deux anneaux dans ses tirages ; une charge ne monte jamais hors d'elles ; jamais trois anneaux. Sous le mur : les trois faits rapportés à la section 421.

**Ce qu'il déclare ne pas avoir contrôlé.** Le moteur de l'auteur. L'ouvrage de Björner et Brenti. Mes graines exactes. Les 14 survivants à 400 balayages (il en a 3 : 2 908 à 2 929 constituants, 99,7 % d'empêchés). La distance au départ et les degrés. Le lancement arrêté. Les changements du registre de validation. Les faits de X-25 bis. Le chapitre de trois citations du livre : je l'ai contrôlé après lui, par programme, pour les douze citations du livre (chapitres 4, 5, 9 et 11).

**Ce qui reste hors de tout audit.** Les changements du registre. Les corrections faites après son passage, dont cette section.

## 426. Ce que cela donne, et ce que cela ne donne pas

Cela donne une lecture : la charge que l'auteur a mesurée dans son moteur se définit telle quelle sur la surface du tissu de contact, et ce que chaque naissance fait aux charges y est une loi démontrée (T45). Cela donne trois mesures : la charge nulle est atteinte au palier 1 et franchie au palier 2 quand toutes les cellules enfantent, franchie à la génération 4 sous la règle de T35 ; seuls les liens les plus jeunes gardent une charge positive ; un quart des tuiles sont fermées, ou une seule. Et cela donne un fait sous une règle du pilote : pris comme un mur, le paroxysme fige le tissu ou le réduit à deux brins qui poussent en ligne droite.

Cela ne donne ni l'atome, ni le proton, ni le premier étage. Ni liant, ni bain. Ni le temps 3 : rien ne s'use, rien ne cède. Aucune grandeur n'est confrontée à une mesure. Aucune porte ne bouge. Le bloc de l'auteur reste : TOE démontrée : NON.

## 427. Suite, sur la même ligne

1. Ce qui manque au tissu pour monter la première marche : que des liens puissent se défaire. Trois voies, dans les textes de l'auteur : le lien usé qui se divise (ligne B16) ; les deux lignées et leur rencontre (lignes C1 à C8) ; le moteur de l'auteur lui-même, où la démolition existe. La plus courte : rejouer ses quatre mesures du tome V343 sur son moteur, puis y compter ses deux horloges selon la charge.
2. Sous le mur : placer le mur à une autre charge (c'est un paramètre du pilote, non de l'auteur), et comprendre pourquoi deux brins, depuis K comme depuis R. **[X-46 : ChatGPT donne un énoncé, qu'il note [T] sous les hypothèses de ce tissu, preuve non certifiée : sans anneau fermé, le graphe dual des tuiles est un arbre dont le squelette, feuilles retirées, est un chemin ; il ne pourrait donc pas y avoir plus de deux directions de croissance. Éprouvé par le pilote sur les 4 909 états sans anneau jusqu'à douze constituants, depuis le départ à six, sans exception (`calculs/x46_contre_calcul_chatgpt_mur.out`) ; R n'est pas éprouvé, et les brins d'ici comptent plus de 700 constituants. Si la preuve est juste, cela dit pourquoi pas plus de deux brins ; pas pourquoi deux.]**
3. Éprouver (R), (F) et (G) contre les textes de l'auteur.

## 428. Fichiers

- `calculs/x40_les_etages_prediction.txt` : prédiction scellée.
- `calculs/x40_etages.py`, qui importe `calculs/x38_chaine.py`. Sorties : `x40_S3_7.out`, `x40_paliers_6.out`, `x40_T35_1_15.out`, `x40_T35_16_15.out`, `x40_T35_bilan.out`, `x40_T46.out`, `x40_mur_1_10.out`, `x40_mur_11_10.out`, `x40_mur_bilan.out`, `x40_barreaux.out`.
- Ajouts non scellés : `calculs/x40_ajout_mur_synchrone.py` (sortie `x40_ajout_mur_synchrone_12.out`) ; `calculs/x40_ajout_mur_long.py` (sorties `x40_ajout_mur_long_1_10.out`, `x40_ajout_mur_long_11_10.out`, `x40_ajout_mur_long_bilan.out`, `x40_ajout_mur_forme_1_7.out`) ; `calculs/x40_ajout_deux_anneaux.py` (sorties `x40_ajout_deux_anneaux_construit.out`, `x40_ajout_deux_anneaux_hasard_1_6.out`) ; `calculs/x40_ajout_barreaux_mur.py` (sorties `x40_ajout_barreaux_mur_1_20.out`, `x40_ajout_barreaux_mur_bilan.out`).
- Contre-audit : `calculs/x40_contre_audit_rapport.md` (rapport, versé tel quel) ; `calculs/x40_contre_audit/` (son code, `ca40.py` et `ca40_citations.py`, et ses sorties).

TOE démontrée : NON. Portes physiques : 0/7.
