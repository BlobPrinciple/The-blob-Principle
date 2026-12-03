# X-50 — contre-audit indépendant

3 décembre 2026, 7 h 51 (heure de `date`). Seconde instance ; programmes écrits sans importer ceux du pilote ; aucun fichier du pilote modifié ; ni commit, ni poussée, ni installation. Mes pièces : `x50_contre_audit/ca_capture.py` (point D, avec mon contrôleur de variété), `ca_capture_extension.py`, `ca_contact.py` (A), `ca_trame.py` (B et témoins), `ca_valence.py` (E), et leurs `.out`.

## Ce que je confirme

**D. Capture sur la trame (priorité 1) : nombres retrouvés, mais la suite dépend du fil.** Ma trame : cellule (x0,x1,x2,x3) de niveau k, battement d = 3 − (k mod 3), fil x0–xd, filles de C-136c, tétraèdre de départ (0,0,0), (1,0,0), (1,1,0), (1,1,1). Une passe est simultanée : les fils admissibles sont fixés au début de la passe. Fil capturé : un fil intérieur, désigné par ses six cellules, dont **aucun bout n'est sur le bord** (rangs 52 et 55 de ma liste ; 4 fils de ce type sur 56). Ce fil donne exactement la table de 521 :
- N vaut 1 018 ; 2 018 ; 3 970 ; 7 730 ; 15 058 ; 29 250 ;
- la dette vaut 6 ; 30 ; 126 ; 462 ; 1 326 ; 3 518 ;
- les cellules en attente sont 6 ; 18 ; 66 ; 210 ; 402 ; 866 ;
- le volume en retard vaut 6 ; 12 ; 24 ; 42 ; 54 ; 68,5 ;
- la valence reste 6 ;
- variante a : N/2^t vaut 0,865 au battement 16 ;
- variante b : 2^16 cellules en un battement.

L'extension sur douze battements donne 83,62 ; 92,12 ; 101,12 ; 110,02 ; 114,77 ; 119,61, la dette 465 358 et 24 562 cellules en attente au battement 21. Mon contrôleur (lien de chaque sommet : sphère ou disque, sans pincement) passe jusqu'au battement 14. **Avec un fil dont un bout est sur le bord** (mon rang 0, qui est le « rang 5, bouts à 0 et 1 » du pilote), on obtient d'autres nombres :
- volume en retard : 6 ; 11 ; 19 ; 29,25 ; 35,5 ; 42,88 ;
- dette : 6 ; 28 ; 104 ; 338 ; 906 ; 2 278.

Le pilote a calculé ce cas (`x50_capture.out`), mais le carnet ne le donne pas. Le retour exact sous b tient aussi pour ce fil : 2 278 divisions rendues pour une dette de 2 278.

**A. Tissu de contact, paliers 0 à 6 : identique à la table de 520.** Constituants, liens, degré maximal et diamètre exact concordent (5/10/4/1 … 3 330/15 210/548/4).

**B. Trame : confirmée.** 8, 64, 512 et 4 096 cellules ; 10, 35, 165 et 969 sommets ; distance entre fondateurs 2, 4, 8 et 16, pour les six paires ; variété aux générations 3, 6 et 9, contrôlée par mon propre contrôleur. Témoins de Dot : « un sommet commun » et « une arête commune » échouent ; « une face commune » et le bord du simplexe passent. Mon premier contrôleur laissait passer l'arête commune, faute de tester le pincement du lien ; c'est corrigé. Le critère « lien = sphère ou disque » doit s'entendre avec ce test.

**E. Les dix-huit états de la borne de Dot : confirmés.** Au plus 2 cellules terminales, en 3 coupes au plus.

**Citations.** Toutes les citations « » sont des sous-chaînes exactes d'un fichier du dépôt, sauf trois groupes :
- les deux paroles de l'auteur du 3 décembre, qui sont hors de mon contrôle ;
- les titres de Lovelock et de Dey et al., qui ne sont pas dans le dépôt et que je n'ai pas vérifiés.

**Erratum (517).** Les passages visés de X-49 existent bien :
- 508 : « son résumé ne dit pas quel jeu de supernovas porte le 3,2 σ » ;
- condition 3 : « vraisemblablement » ;
- 510 : « L'expansion pure est la position gravée ».

Le point 3 est cohérent avec la correction « échange net nul à chaque instant ».

**Nombres.** Les nombres de 515, 518, 520 et 521 se retrouvent dans les sorties ou s'en déduisent : rapports 3,0 ; 3,7 ; 3,2 ; 1,9 ; 2,2 et 5,0 ; 4,2 ; 3,7 ; 2,9 ; 2,65 ; ajouts 24 ; 44,5 ; 32,6 ; 18,5. **Absents de toute sortie, calculés dans le texte :** 0,57 et « de l'ordre de 145 ».

## Ce que je corrige (phrase de remplacement proposée)

1. **521, départ g₀ = 12.** Il n'y a pas « la même suite » : les cinq premiers termes sont égaux, le sixième vaut 69,0 (et non 68,5), et la dette 3 534 (et non 3 518). Remplacer par : « Départ g₀ = 12 : 6 ; 12 ; 24 ; 42 ; 54, puis 69,0 (dette 3 534 au lieu de 3 518). »
2. **521, dépendance au fil (manque).** Ajouter : « La suite dépend de la place du fil : avec un bout sur le bord (rang 5), le volume en retard vaut 6 ; 11 ; 19 ; 29,25 ; 35,5 ; 42,88 et la dette 2 278 au battement 15 ; le retour exact sous b tient aussi. »
3. **« Le blocage est local … la région retenue reste bornée [M] » : trop fort.** Seul le volume en retard ralentit, et sa limite est extrapolée d'un rapport (0,57) dans une suite de rapports qui décroît (1,85 ; 0,73 ; 0,57). Les cellules en attente et la dette croissent sans borne, et le retard du cœur croît d'un niveau par battement. Remplacer par : « Le blocage reste concentré : hors d'environ 4 côtés de cellule autour du fil, aucun retard ; le volume en retard ralentit (+18,5 sur les trois derniers battements) et sa limite, si le dernier rapport se maintient, serait de l'ordre de 145 cellules du battement de capture [estimation, hors scellé]. Le retard du cœur, lui, croît sans borne. »
4. **« Le retour est exact » : présenté comme un résultat, c'est en partie une identité.** Chaque division ajoute une cellule ; atteindre 2^t demande donc exactement la dette en divisions. Ce qui est mesuré, c'est que la règle de conformité permet de tout rattraper en un battement. Remplacer par : « Sous la variante b, la règle de conformité laisse rattraper tout le retard en un battement : le tissu redevient la trame libre (2^t cellules au même niveau). Que les divisions rendues égalent la dette est une identité de comptage. »
5. **« Dans cette trame, le retour des simplexes est ce qui garde le tissu régulier » : glissement de vocabulaire.** Le rattrapage de la variante b est une règle du pilote, pas le retour au simplexe de l'auteur. Remplacer par : « Dans cette trame, c'est la règle de rattrapage (variante b), posée par moi, qui rend le tissu régulier. »
6. **« Blocage, tension croissante, reprise et retour exact tiennent donc dans le tissu étendu, ce que le 12 novembre n'obtenait pas » : comparaison inexacte.** C-140c (section 46) obtenait un cycle endogène : blocage par la fermeture, usure comptée, rupture, reprise, récurrent et redémarrant depuis un porteur. Ce cycle était sans espace. C-141c (section 49) obtenait l'espace sous usure, sans libération. Ici, la capture et la libération sont imposées à date fixe : le cycle n'est pas obtenu, il est commandé. Remplacer par : « Dans le tissu étendu, un blocage imposé reste concentré, la dette grandit, et une libération imposée suivie du rattrapage rend la trame libre. Le 12 novembre, C-140c obtenait le cycle sans l'espace, par usure ; ici l'espace est gardé, mais la capture et la libération sont posées par moi : le cycle reste à obtenir (loi de libération, 526.1). »
7. **525, même correction** : « un blocage qui reste local ; […] une reprise qui rend exactement ce qui a été retenu » devient « un blocage imposé qui reste concentré ; une reprise imposée qui, avec la règle de rattrapage, rend la trame libre ».
8. **520, énoncé [T].** La preuve tient pour une distance qui ne croît pas, mais il manque trois hypothèses :
   - (i) le nouveau-né touche, dès sa naissance, un constituant d'une génération antérieure ;
   - (ii) « dimension » signifie dimension de croissance, ln N / ln diam (ou volume des boules), et non une autre notion ;
   - (iii) la borne porte sur le diamètre ; c'est ce qui suffit ici.

   Remplacer la deuxième phrase par : « Si chaque nouveau-né touche, dès sa naissance, un constituant d'une génération antérieure, le diamètre, compté en contacts, croît au plus de 2 par génération ; un nombre de constituants exponentiel n'a alors aucune dimension de croissance finie (ln N / ln diam → ∞) dans cette distance. »
9. **524, K2.** « même suite aux deux départs » devient « même suite sur cinq battements aux deux départs, pour des fils sans bout au bord ; autre suite pour un fil touchant le bord ».

## Ce que je n'ai pas contrôlé

- **C.** La scission de sommet (200 tirages, cycle par tous les voisins, graphe complet de 6 à 12 sommets) n'est pas refaite, faute de temps.
- **A.** Les paliers 7 et 8 ne sont pas contrôlés.
- **B.** La génération 12 et au-delà ne sont pas contrôlées, ni l'appariement de P7.
- **D.** Le contrôle de variété n'est pas fait après le battement 14. L'étendue (1,31 ; 0,96 ; 0,35) et les retards moyens par distance ne sont pas recalculés ; ils figurent dans la sortie du pilote.
- **Erratum 517, points 1 et 2.** Les chiffres attribués à Dot (Dovekie 3,2 ; Pantheon+ 3,0 ; Union3.1 3,5 ; 2,7 sans supernovas ; DES 2,8 sans DESI avec le fond diffus) ne sont pas revérifiés aux sources.
- **Lovelock (523) et les sources de 519** ne sont pas vérifiés.
- **Statuts et scellés (524).** Seules les lignes K2 à K7 et P5 à P6 sont lues. Les deux scellés sont antérieurs à leur calcul selon le carnet (commits 385e743, c8da145) ; je n'ai pas refait les horodatages.
- Les paroles de l'auteur et les échanges avec Dot ne sont pas vérifiables.

## Résumé (300 mots au plus)

Les recalculs faits avec mes programmes confirment tout ce qu'ils couvrent.
- **Tissu de contact (A), paliers 0 à 6 :** les comptes, les liens, le degré maximal et le diamètre exact sont ceux de la section 520.
- **Trame 3-2-1 (B) :** 2^g cellules ; distances entre fondateurs 2, 4, 8 et 16 ; variété jusqu'à la génération 9.
- **Témoins de Dot :** ils échouent bien, à condition que le contrôleur teste le pincement du lien.
- **Borne de Dot (E) :** au plus deux cellules terminales, en trois coupes au plus.
- **Capture (D) :** avec un fil intérieur sans bout sur le bord, je retrouve toute la table 521 (6 ; 12 ; 24 ; 42 ; 54 ; 68,5 ; dette jusqu'à 3 518) et l'extension (jusqu'à 119,61), ainsi que le retour en un battement sous la variante b.

**La suite dépend du fil.** Avec un bout sur le bord, elle devient 6 ; 11 ; 19 ; 29,25 ; 35,5 ; 42,88 (dette 2 278) ; le pilote l'a calculée sans la reporter au carnet. À g₀ = 12, la « même suite » diverge au sixième terme (69,0 ; dette 3 534).

**Présenté plus fort que le calcul.**
- **« Le blocage est local … reste bornée » :** seul le volume en retard ralentit, et la limite de 145 est extrapolée d'un rapport ; la dette, les cellules en attente et le retard du cœur croissent sans borne.
- **« Retour exact » :** que les divisions rendues égalent la dette est une identité de comptage. Ce qui est mesuré, c'est que le rattrapage se fait en un battement.
- **« Le retour des simplexes garde le tissu régulier » :** c'est la règle de rattrapage du pilote, pas le retour de l'auteur.
- **« ce que le 12 novembre n'obtenait pas » :** C-140c obtenait un cycle endogène sans espace. X-50 garde l'espace avec une capture et une libération imposées à date fixe ; le cycle n'y est pas obtenu.

**Énoncé [T] de 520 :** juste, mais il faut préciser que le nouveau-né touche dès sa naissance un constituant plus ancien, et que la dimension est une dimension de croissance.

**Non contrôlé :** la scission de sommet (C), les paliers 7 et 8, les chiffres attribués à Dot dans l'erratum, Lovelock, et les paroles de l'auteur.
