# X-51 — contre-audit indépendant

7 décembre 2026, 18 h 26 (heure de `date`). Seconde instance du pilote. Mes programmes n'importent aucun module du pilote. Je n'ai modifié aucun de ses fichiers ; je n'ai rien commité, rien poussé, rien installé.

Mes pièces sont dans `x51_contre_audit/` :
- `ca_moteur.py` : mon moteur d'usure sur la trame 3-2-1, en coordonnées entières exactes ;
- `ca_r1.py`, `ca_r2.py`, `ca_r3.py` et `ca_verrou.py`, avec leurs sorties `.out`.

`ca_verrou.py` emprunte le contrôleur de variété de mon contre-audit de X-50 (`x50_contre_audit/ca_capture.py`).

Le contrôle Lean a été rejoué sur une copie hors du dépôt : la sortie est identique ligne à ligne.

J'ai lu en entier, en PDF, la source de la section 535 : R. Stevenson, Math. Comp. 77 (2008), p. 227-241.

## Corrections, de la plus grave à la moins grave

**1. R3 : la lecture attribue à A ce que fait B (section 534 ; section 538).**
- Phrase visée : « Une région durcie dure donc plus longtemps au contact d'une autre qui dure : la phrase de l'auteur sur la structure qui ajoute de la solidité est obtenue ici sans être posée ».
- Ce qui est faux :
  - Dans la sortie du pilote comme dans la mienne, A cède toujours au battement 15.
  - « B seul », sans que A soit durci, retarde la région de A exactement autant que « A et B à 0 contact ». Le pilote trouve 30, 78, 132 et 258 cellules en retard aux battements 15 à 18 dans les deux cas, et un rattrapage au battement 19 dans les deux cas.
  - La solidité de A ne joue donc aucun rôle. Ce que l'on observe, c'est que le retard de B s'étend à ses voisines par la règle de conformité. Cette règle est posée : un fil ne cède que si toutes ses cellules le désignent.
  - Rien ne dure plus longtemps par l'effet de la structure voisine, et la phrase de l'auteur n'est pas obtenue.
  - À un contact, le détail dépend du choix de B. Avec mon B, la région de A n'est pas rattrapée au battement 15 (10 cellules encore en retard).
- Correction : « Le retard d'un fil durci s'étend à ses voisines par la règle de conformité, sur un contact environ en six battements. Il recouvre la région de A quand B est à 0 ou 1 contact ; B seul donne le même retard, et A cède toujours à son heure. Ce n'est pas un effet de la solidité de A, et la phrase de l'auteur n'est pas obtenue. »

**2. « Portée » de la section 535 et section 538 : présentées bien plus fort que ce qui est établi.**
- Phrases visées :
  - « L'espace de la trame tient quoi que fasse la matière : aucune loi de solidité, aucun bain, aucune capture ne peut le bloquer pour toujours ni le déformer hors de ses trois formes » ;
  - « un espace dont on sait maintenant, par théorème et par contrôle, qu'il tient pour toute loi de solidité ».
- Ce qui est faux :
  - **Une capture est une solidité infinie.** L'énoncé l'exclut par hypothèse (« pourvu que chaque solidité soit finie »). Dire qu'aucune capture ne peut bloquer l'espace contredit cette hypothèse.
  - **Le bain n'est pas modélisé.** Le théorème ne porte que sur des solidités fixées une fois, quand toutes les cellules du fil le désignent.
  - **Les trois formes ne disent rien de la matière.** Elles valent pour toute suite de bissections de Maubach du Kuhn (théorème 2.1), quelles que soient les solidités.
  - **La variété est acquise par construction.** Le moteur ne coupe un fil qu'avec toutes ses cellules, c'est-à-dire qu'il ne fait que des raffinements conformes. Un raffinement conforme par bissection d'un tétraèdre est toujours une boule triangulée.
  - Le seul contenu non trivial est l'absence de blocage définitif (point 2). C'est, à peu de chose près, le cas ℓ(T) = 0 de la preuve du théorème 5.1 de Stevenson : la procédure *refine* ne fait aucun appel récursif depuis une cellule de niveau minimal.
- Correction :
  - Titre de 535 : « Le verrou de progression : aucun blocage définitif, quelle que soit la loi de solidité finie ».
  - Remplacer la « Portée » par : « Dans ce moteur, aucune loi qui fixe une fois pour chaque fil une solidité finie ne bloque le tissu pour toujours ; la variété et les trois formes sont des propriétés de la règle de bissection conforme, indépendantes des solidités. Une capture (solidité infinie) et le bain sont hors de l'énoncé. »
  - En 538 : « … et un tissu dont on sait, par théorème (sous les hypothèses de 535) et par contrôle, qu'aucune loi de solidité finie ne le bloque pour toujours ».

**3. Section 538 : « la chaîne du point au premier tétraèdre, vérifiée par la machine ».**
- Ce qui est faux : Lean vérifie des énoncés d'arithmétique, pas la chaîne.
  - `Boucle n` signifie seulement « trois éléments distincts de Fin n » : aucune relation de lien n'y figure.
  - `premiere_fermeture` revient à : 2^g ≥ 3 si et seulement si g ≥ 2, et 2² = 4.
  - `dimension_trois` est l'égalité 2² − 1 = 3.
  - Que la mitose « tous ensemble » avec héritage intégral rende tous les porteurs liés, qu'une boucle soit une fermeture, et que quatre porteurs liés forment un tétraèdre de dimension 3, tout cela est dans les mots, non dans le fichier.
  - Le carnet le dit à moitié (« Le premier est élémentaire »).
- Correction : « des étapes arithmétiques de la chaîne (le compte 2^g et le seuil de trois porteurs), vérifiées par la machine ; leur lecture comme fermeture et comme dimension reste sur le papier ».
- Dans le tableau de 536, la ligne `dimension_trois` doit être marquée « arithmétique ; aucune notion de dimension dans le fichier ».

**4. Sections 532 et 538 : « La cadence n'est pas posée : elle sort de la valence des fils » et « le tour frein, usure, libération, reprise suit une seule loi ».**
- Ce qui est faux :
  - S = a × soutien est posé, et la lecture « solidité = soutien » est marquée [H] en 530. Le délai de chaque fil est donc posé égal à sa valence, à un facteur près. La cadence 1/6 n'en sort pas : elle y est mise.
  - Le « freinage progressif » du master se retrouve parce que la loi le contient. Ma loi A2 (S = 3 × niveau) donne un freinage tout aussi « progressif » et uniforme : niveaux 14 à 14 après 275 battements.
  - « Sans date ni main » : la date de chaque libération est fixée par S, qui est une loi choisie par le pilote. La critique de X-50 (« cycle commandé ») est déplacée, non levée.
  - Dot le dit lui-même (537) : « c'est la loi d'usure choisie qui en fait des délais ».
- Correction en 532 : « Une fois posé S = soutien [H], la cadence du cœur vaut 3/(6 + 4 + 8) = 1/6 ; ce qui ne dépend pas d'un choix, ce sont les valences 6, 4 et 8. »
- Correction en 538 : « aucune date n'est fixée à la main : chaque durée de blocage est fixée par la loi de solidité choisie ».

**5. Point 3 de la section 535 : démontrable, mais la preuve écrite ne le démontre pas.**
- Phrase visée : « les cellules d'un même niveau qui contiennent e sont les mêmes dans tout tissu où elles sont toutes présentes ».
- Ce qui manque : montrer que, quand toutes les cellules qui contiennent e le désignent, elles sont toutes du même niveau et forment l'étoile de e dans la trame uniforme de ce niveau.
- Ce qui le donne : la seconde branche du corollaire 4.6, que le carnet omet. Une voisine plus ancienne d'un niveau est telle que « T est compatible avec l'une des filles » de cette voisine. Elle ne désigne donc pas e. Toutes les cellules sont alors du même niveau. Leur étoile, fermée autour de e (ou allant d'un bord à l'autre), coïncide avec celle de la partition uniforme, qui est conforme (théorème 4.3).
- Correction : réécrire la preuve ainsi, ou abaisser le point 3 à [M] pour la partie « au cœur 6, 4 ou 8 ».
- Le soutien est le nombre de triangles (plus un au bord). Le « 6, 4 ou 8 » ne vaut que pour les fils intérieurs.

**6. Point 1 de la section 535 : la récurrence est juste, mais deux hypothèses ne sont pas écrites.**
- (i) Le tissu est conforme à tout instant, passe après passe. C'est un invariant du moteur : un fil coupé l'est par toutes ses cellules, ce qui est la coupe simultanée d'un ensemble fermé, comme dans *refine*. Il faut le dire et le prouver en une ligne.
- (ii) Les cellules autour d'un fil se suivent face à face, en cycle pour un fil intérieur et en chaîne d'un bord à l'autre pour un fil de bord. C'est vrai parce que le tissu est une variété (une boule).
- (iii) Le corollaire 4.6 n'exige pas, chez Stevenson, que P soit conforme. Le carnet ajoute « conforme » : c'est sans dommage. Il omet en revanche la seconde branche du corollaire (voir le point 5).
- Le point 2 suit bien du point 1. Tous les fils des cellules de niveau minimal sont demandés dès que ce niveau est atteint, et aucune cellule de ce niveau ne peut naître ensuite. D'où une attente au plus égale à la plus grande solidité en jeu plus un, ce que mes sept lois confirment.
- **Statut :** [T, sous condition] est mérité pour les points 1, 2 et 4, à condition d'écrire les hypothèses (i) et (ii) et la dépendance à Stevenson, dont les preuves sont courtes et que j'ai lues. Pour le point 3, le statut ne vaut qu'avec la preuve du point 5. Le titre et la « Portée » doivent descendre (correction 2).

**7. Attentes U9 et U10 (section 539) : jugées sur une épreuve qui n'est pas celle du scellé.**
- Le scellé posait x = 3 et 12. U9 annonçait un rattrapage au battement 12 + 4, U10 un rattrapage au battement 12 + 13.
- L'épreuve faite porte sur x = 2 et 6. « Tenue (battement 15) » pour U9 et « tenue à 0 et 1 contact » pour U10 jugent une autre épreuve.
- Correction : « U9 et U10 : non évaluées telles que scellées (écart déclaré en 529.3) ; sur l'épreuve réduite, A seul rattrape au battement 15 = 12 + 2 + 1 ; à 2 contacts, la région de A n'attend pas B. »

**8. Attentes U7 et U8 : verdicts tirés d'un seul tirage, qui ne tiennent pas en statistique.**
Sur trois tirages de ma propre fonction de hachage (`ca_r2.out`) :
- q = 0,2 : cadence 0,38, 0,47 et 0,50. Un tirage sur trois est dans la fourchette scellée (0,17 à 0,40).
- q = 0,05 : écart 11, 8 et 9 quand le niveau moyen atteint 15. Un tirage sur trois dépasse 10.
- q = 0,5 : écart 13, 10 et 14. Un tirage sur trois tient.

Correction : « U7 (q = 0,2) et U8 : verdict qui dépend du tirage (un seul tirage au carnet ; sur trois tirages indépendants, l'issue change) ». La moyenne par cellule, déclarée en 529.8, n'en est pas la cause : ma cadence suit la même définition que celle du pilote.

**9. Section 535, « D’où cela vient » : le corollaire 4.6 est cité sans sa seconde branche, et la règle n'est pas celle de Stevenson à la lettre.**
- Stevenson écrit le corollaire avec des simplexes étiquetés (x0, …, xn)_γ. Ses filles sont (x0, z, x1…xγ, xγ+1…x_{n−1}) et (xn, z, x1…xγ, x_{n−1}…xγ+1).
- La règle de C-136c est celle de Maubach, dans une autre écriture. Stevenson dit lui-même qu'elle est la même règle « in different notation ».
- J'ai vérifié par calcul, depuis le Kuhn (0,0,0), (1,0,0), (1,1,0), (1,1,1), avec d = 3 d'un côté et le type 0 de l'autre : les deux règles donnent les mêmes simplexes et les mêmes arêtes de raffinement à chaque niveau, de 1 à 9. La racine est bien le Kuhn de type 0 du théorème 2.1.
- Le théorème 2.1 dit « at most n different shapes » : au plus 3, ce qui confirme le point 4.
- Les conditions (a) et (b) sur P0 sont vides pour un seul tétraèdre, qui est en outre d'un type fixé.
- Correction : citer les deux branches du corollaire et la définition N(P, T) = « voisines de T dans P qui contiennent l'arête de raffinement de T ». Retirer « dans une partition conforme », que Stevenson n'exige pas. Écrire « même règle que celle de Stevenson, dans l'écriture de Maubach (vérifiée jusqu'au niveau 9) ».

**10. Section 535, C2 : le contrôle du pilote est plus faible que le corollaire.**
- `x51_verrou.py` accepte toute voisine plus ancienne d'un niveau, sans vérifier que l'une de ses filles désigne le fil de T.
- Mon contrôle vérifie le corollaire complet. Sur 2 986 716 couples et sept lois, il ne trouve aucune exception : la conclusion tient.
- Correction : « C2 vérifie les niveaux ; la seconde condition du corollaire n'est pas contrôlée » ; ou citer le contre-audit.

**11. Section 535 : « 421 081 cellules y dérogent ».**
- Ce nombre est une somme sur les battements : les mêmes cellules sont comptées à chaque battement où elles dérogent. Ce ne sont pas 421 081 cellules.
- Le résultat n'est d'ailleurs pas surprenant : au-delà de la voisine plus ancienne, le corollaire ne dit rien de e.
- Correction : « 421 081 constats (cellule × battement) ».

**12. Remarque c_e = 6 − n_e (section 532).**
- Avec a = 1, S = n_e : écrire « 6 − c_e » est un changement de notation.
- « Les charges 0, +2 et −2, de somme nulle » revient à 6 + 4 + 8 = 3 × 6.
- Rien du tome V343, qui définit c_e et son cycle dans son propre moteur, n'est retrouvé ici.
- Correction : « Remarque de notation : avec a = 1, la durée de blocage d'un fil intérieur est n_e, soit 6 − c_e dans l'écriture du tome V343 ; cela ne relie pas les deux moteurs. »

**13. Section 532 : le « freinage progressif » du master.** Le master parle d'étapes : l'arête, le triangle, le tétraèdre. Ici, toutes les cellules sont des tétraèdres dès le départ, et le frein est la loi S = soutien. La correspondance est une lecture et doit être marquée [H] (voir la correction 4).

**14. Antériorité.**
- Le commit `75d9bdf` porte 17 h 36 min 22 s ; le carnet écrit 17 h 36 min 26 s. Si 26 s est l'heure de la poussée, il faut le dire.
- `0409e60` : 17 h 55 min 51 s, conforme au carnet.
- Toutes les sorties sont postérieures à leur scellé : premier scellé à 17 h 36 et sorties à 17 h 40 et 17 h 41 ; second scellé à 17 h 55 et `x51_verrou.out` à 17 h 58.
- Les programmes ne sont pas scellés, ce que le scellé 1 annonce honnêtement.

## Ce que le pilote aurait dû déclarer en tête

1. **La correction de 529.1 est aussi un choix de sens.** Un fil peut-il être usé et céder au même battement ? Ce choix fixe une durée de blocage égale à S plutôt qu'à S − 1. Il décide du verdict de U4 : avec S − 1, les durées au cœur seraient 5, 3 et 7, et la cadence 1/5, hors de la fourchette scellée. Le texte du scellé ne tranchait pas. Il faut dire que ce choix a été fait après avoir vu les sorties, et qu'il fait tenir U4 pour a = 1.
2. **La reprise est instantanée par règle.** Une cellule en retard se divise « autant de fois que la règle le permet » dans un seul battement. Une région libérée rattrape d'un coup tous les niveaux qui lui manquent. Avec un piège de 60 battements sur le fil de la racine, mon moteur tente ainsi des dizaines de niveaux en un battement : le calcul déborde la mémoire. Le carnet parle de « reprise » sans dire que sa durée est nulle par construction.
3. **L'arrondi au-dessus pour a = 1/2** n'est écrit que dans le second scellé. Le premier écrivait S = a × soutien.
4. **Le théorème est celui de la littérature**, appliqué à ce moteur. Ce que X-51 ajoute, c'est l'application et le contrôle, non le verrou lui-même. La règle d'usure n'y entre que par la finitude de S.

## Ce que j'ai refait

- **R0 et R1** (`ca_r1.out`) : mon moteur retrouve exactement les nombres du pilote.
  - R0 : 4 096 cellules, 969 sommets, degré 26, fondateurs à 16 contacts.
  - R1, a = 1 : 75 battements, 36 262 cellules, niveaux 15 à 37 ; le niveau minimal monte aux battements 3, 5, 8, 12, 16, 21, 27, 31, 39, 45, 49, 57, 63, 67, 75 ; durées au cœur 6, 4 et 8 (valences 6, 4 et 8).
  - R1, a = 1/2 : 39 battements, 34 480 cellules, niveaux 15 à 38 ; durées 3, 2 et 4.
  - Dans les deux cas, la durée de blocage est égale à la solidité, sans exception ; le degré vaut 26.
- **R2, en statistique** : trois tirages par q, avec ma propre fonction de hachage, puisque le tirage du pilote est attaché à sa numérotation. Les ordres de grandeur sont les mêmes : cadences d'environ 0,9 ; 0,38 à 0,50 ; 0,17 à 0,21. Les rapports ln N / ln d vont de 2,72 à 3,34, et le degré vaut 26. Les verdicts U7 et U8 dépendent du tirage (correction 8).
- **R3** (`ca_r3.out`), avec mon propre choix de A et de B :
  - A seul : rattrapage au battement 15 ;
  - B seul : battement 19 ;
  - A et B à 0 contact : battement 19 ;
  - à 1 contact : battement 19, avec une région qui ne rattrape pas au battement 15 ;
  - à 2, 3 et 4 contacts : battement 15.

  Le tableau du pilote est retrouvé, au détail près du cas à 1 contact, qui dépend de B.
- **C1 et C2 avec mon moteur** (`ca_verrou.out`), sur sept lois. Quatre sont les siennes : L1, L5, L6 et L7, avec mon hachage. Trois sont adverses, de mon choix :
  - A1 : bord libre, intérieur 15 ;
  - A2 : S = 3 × niveau ;
  - A3 : piège local de 60.

  Résultats :
  - 703 837 contrôles de C1 et 2 986 716 contrôles du corollaire complet, sans aucune exception ;
  - 3 formes partout, degré 26, variété à la fin ;
  - plus longue attente du niveau minimal au plus égale à la plus grande solidité plus un (8 ; 7 ; 11 ; 41 ; 39).

  Limite : A1 et A3 ont atteint le plafond de 12 000 cellules avant qu'un fil durci ne cède ; elles n'éprouvent pas les longues attentes. A2 et L7 les éprouvent.
- **Identité de la règle avec celle de Stevenson** : mêmes simplexes et mêmes arêtes de raffinement aux niveaux 1 à 9.
- **Lean** : rejoué hors du dépôt, sortie identique.
  - `borne_de_Dot` transcrit fidèlement la règle 3-2-1 : la fille 1 garde les places, la fille 2 décale les places k ≤ d de un, et d devient 3, 2, 1 puis de nouveau 3. Le carburant de 8 renvoie 1 000 s'il s'épuise, donc la borne prouvée exclut tout épuisement. Les dix-huit états sont couverts.
  - Le passage « valence ≤ double de la valence de départ » (somme sur les cellules de départ) reste sur le papier, comme pour `pas_de_dimension_finie`, ce que le carnet dit honnêtement.
  - Pour `pas_de_dimension_finie`, deux points ne sont pas dans le fichier : le lien entre `boule` et le tissu de contact, et l'hypothèse « tout nouveau-né touche un constituant plus ancien ».
- **Citations** : toutes les citations entre « » sont des sous-chaînes exactes d'un fichier du dépôt ou du texte du master V346. Deux d'entre elles ne le sont que du scellé lui-même, ce que 529.4 déclare.

## Ce que je n'ai pas pu refaire

- Je n'ai lu Maubach (1995) que par la phrase de Stevenson qui en dit l'équivalence.
- Les preuves de Stevenson sont lues, non vérifiées par la machine. Le théorème 4.3 renvoie à Traxler (1997, §5), que je n'ai pas lu.
- Je n'ai pas refait les nombres de R2 du pilote tirage pour tirage, ni ceux de L3 et L4.
- Le contrôle de variété aux 23 battements de R2 n'est pas refait.
- La reproduction de Dot n'est pas vérifiable.
- La parole de l'auteur de 17 h 24 et son récit à Dot ne sont pas versés.

## Verdict

Les mesures sont justes et reproduites. Le théorème de progression est vrai, mais il vient de la littérature ; ses hypothèses sont à écrire, et la preuve du point 3 est à compléter.

La « Portée » de 535, la lecture de R3 et la section 538 vont bien au-delà de ce qui est établi. R3 n'obtient pas la phrase de l'auteur, et Lean ne vérifie que l'arithmétique de la chaîne.

Le statut [T, sous condition] tient pour les points 1, 2 et 4 avec les hypothèses écrites. Le titre de 535 et la portée doivent descendre.
