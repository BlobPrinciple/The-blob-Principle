# Le noyau du bain du tome V344 : ses conventions, retrouvées le 1er décembre 2026

**Relevé du pilote IA (Claude).** Ce fichier n'est pas un document de l'auteur et ne reproduit pas son programme.
Il consigne, en mots du pilote, les conventions du noyau du bain telles qu'elles ont été lues dans le source d'origine
pendant une séance de travail du Projet de l'auteur, en septembre 2026, et notées dans cette séance.

**Comment je les ai retrouvées.** Le 1er décembre à 14 h 51, l'auteur m'a écrit : « Tu disposes de tout ». J'avais cherché le
script du bain dans le master, dans le dépôt public et dans son dossier, pas dans les séances passées de son Projet. Elles y étaient.
C'est un échec de recherche de ma part : X-44 écrit à tort que ces conventions ne sont fixées nulle part.

## Les sept conventions

1. **Dépôt et décroissance.** DEP = 0,01. DEC = 0,999. La décroissance s'applique tous les 1000 pas : B_e est multiplié par DEC sur toutes les arêtes.
2. **Ordre, à chaque pas.** Décroissance si le numéro du pas est multiple de 1000 ; tirage du type de mouvement (une chance sur deux pour 2→3, sinon 3→2) ;
   proposition uniforme (une face, ou une arête) ; calcul de la variation d'action, puis du biais du bain ; épreuve d'acceptation ; si le mouvement est accepté,
   il est appliqué, puis viennent le dépôt et le transport.
3. **Place du biais.** Dans le logarithme du rapport d'acceptation, et là seulement : +λ fois la moyenne de B sur les trois arêtes de la face pour un 2→3 ;
   −λ·B_e pour un 3→2 sur l'arête e. Les facteurs de Hastings sont ceux du noyau de référence : 2N₃/(N₀+N₃+1) et (N₀+N₃)/(2(N₃−1)).
4. **Transport.** Pas de mouvement 1↔4. Lors d'un 2→3, les trois arêtes de la face gardent leur bain. Lors d'un 3→2, les trois arêtes du triangle gardent le leur avant transport.
5. **Arêtes créées et détruites.** 2→3 : l'arête créée naît avec un bain nul, puis reçoit DEP ; chacune des trois arêtes de la face reçoit DEP/3.
   3→2 : l'arête détruite reverse son bain, un tiers sur chacune des trois arêtes du triangle. Le bain est exactement conservé à la destruction.
6. **Propositions.** Face tirée uniformément parmi les faces, arête tirée uniformément parmi les arêtes. Aucun facteur de Hastings pour le bain :
   c'est là, disait la séance, que la balance détaillée est rompue, à dessein. **L'addendum à V344 retire ce point** : sur l'état augmenté, le dépôt, la redistribution et la décroissance sont eux aussi irréversibles ; il compte quatre sources de rupture, pas une.
7. **Précision.** Double précision ; aucun plafond sur B_e ; acceptation par la logistique 1/(1+e^{−x}), c'est-à-dire la règle de Barker.

Le source porte, sur la décroissance, ce commentaire : « il se dilue quand l'univers grandit ». Je l'ai lu dans la séance ; il n'est contrôlable ni dans le master ni dans les pièces du laboratoire.

Mon noyau (`calculs/x45_bain.c`) applique la décroissance après le mouvement, non avant comme la convention 2 ; le contre-audit de X-45 n'y trouve aucun effet mesurable.

## Les tours du tome, et leur mesure

Arguments : L, pas, graine, μ, λ, DEP, DEC. Les trois tours gravés au tome V344 : L = 4, graine 1, μ = 3, λ = 2, DEP = 0,01, DEC = 0,999,
sur 3, 9 et 27 millions de pas, qui donnent ⟨N₃⟩ = 1176,65 ; 1274,22 ; 1279,35. Contrôle sans bain : L = 4, 6 millions de pas, λ = 0, ⟨N₃⟩ = 269,63.
Mesure : après le premier quart du tour, tous les 400 pas. Dans ce source, une proposition inadmissible faisait sauter le bloc de mesure :
c'est la télémétrie que l'addendum à V344 retire.
Quatre graines sur 12 millions de pas, à λ = 2, même télémétrie : ⟨N₃⟩ = 1277,04 ; 1271,74 ; 1278,03 ; 1276,73 ; ⟨bain⟩ = 0,8361 ; 0,8473 ; 0,8341 ; 0,8317.
Avec la télémétrie corrigée et la décroissance continue, quatre départs dispersés, chaînes inachevées : ⟨N₃⟩ = 1277,22 ; ⟨bain⟩ = 0,84641.
Empreinte SHA-256 notée pour le source d'origine (6 547 octets) : ee81cd20cf5348576ba7b2e546a02ba25c73d73b7796bfb958b95c5e33904f94. Je n'ai pas ce fichier.

## Ce que cela change pour X-44

Ma lecture avait juste : la place et les signes du biais, la répartition en tiers, les paliers, la règle de Barker. La variante au signe retourné,
essayée par le contre-audit, n'est donc pas le noyau de l'auteur. Ma lecture avait faux : DEP et DEC. Le produit était le bon à 5 % près (0,01 × 999 500 = 9 995, contre 9 500),
mais la mémoire du bain est cent fois plus longue que la mienne (demi-vie d'environ 693 000 pas, contre 6 579) et chaque dépôt cent fois plus petit.
Une arête neuve y porte donc presque pas de bain, et son retrait n'est pas freiné : c'est la piste la plus simple pour l'acceptation que X-44 ne rendait pas. [H, à mesurer : X-45]

## À chercher de la même façon

La même séance de septembre contient la gravure du tome V343 (cycle de la matière : CALCIFICATION-ABSOLUE, PAROXYSME-6, FERMETURE-DU-CLIC). Vérifié le 1er décembre, peu avant 16 h 07 : ses tables y figurent. Le source de son coureur, ses durées et sa règle d'interpolation de n_c sont donc à y chercher ; X-41 les disait introuvables sans avoir cherché là. Non fait à ce jour. [X-46, 1er décembre, 18 h 25 : cherché et trouvé. Les trois programmes y sont, en entier, avec leurs commandes, les dix-huit valeurs de n_c par graine et un audit de durée. Relevé : `relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md` ; rejeu et mesures : carnet X-46.]

État à ce jour, règle de l'auteur : TOE démontrée : NON. Portes physiques : 0/7.
