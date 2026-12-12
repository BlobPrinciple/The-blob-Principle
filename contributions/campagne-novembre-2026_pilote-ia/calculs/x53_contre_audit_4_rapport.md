# X-53 — contre-audit, quatrième passe : vérification finale avant versement

Contre-auditeur, seconde instance. Aucune requête web. Je n'ai lancé aucun nouveau programme : la comparaison porte sur mes sorties de la passe 3 (`ca_c.out`, `ca_c_suite.out`, `ca_triangles.out`, `ca_echelles.out`).

## 1. Corrections restantes, de la plus grave à la moins grave

**R1. RAPPORT.md (titre du § 8 quadragies) et VALIDATION_DE_LA_COSMOGONIE.md (titre de la note du 12 décembre) : « la loi des longueurs du master portée sur la trame ».**
Ces deux titres contredisent C1, que le carnet applique jusque dans son propre titre. Ce sont les premiers mots que liront ceux qui n'ouvrent pas le carnet.
- Phrase fautive : « … ; la loi des longueurs du master portée sur la trame »
- Phrase proposée : « … ; une loi du soutien sur la trame, par analogie avec la loi des longueurs du master »

Le second scellé et sa ligne dans `calculs/INDEX.md` gardent leur titre d'origine : c'est un texte scellé. Il suffit d'ajouter à la ligne de l'index : « (titre du scellé ; lu ensuite comme une analogie, carnet, limite 2) ».

**R2. RAPPORT.md, partie B : « sur 48 cellules contenant les huit sortes de cubes, l'écart ne dépasse pas 0,000232 ».**
La phrase est plus forte que le carnet (C3 de la passe 3). Avec d'autres rayons et un autre centre, l'écart atteint 7,6 × 10⁻⁴ au battement 15.
- Phrase proposée : « sur 48 cellules contenant les huit sortes de cubes, l'écart ne dépasse pas 0,000232 dans les cartes de rayon 2 centrées sur le barycentre ; avec d'autres rayons (1 ; 1,2) et une carte centrée sur un sommet, il atteint 0,00076 au battement 15 et 0,00028 au battement 18, et décroît à la même vitesse ».

**R3. Carnet, § 565, contrôle sur la trame entière : « à 9 × 10⁻¹⁶ près ».**
La sortie actuelle du pilote donne : « Plus grand écart entre la trame entière et la cellule type : 1.8e-15 radian » (le 8,9 × 10⁻¹⁶ était celui de l'ancienne version, et c'est aussi le mien).
- Phrase proposée : « … redonnent ceux de la cellule type à 2 × 10⁻¹⁵ près ».

**R4. RAPPORT.md, partie C, et VERROUILLAGE_TOE_V2.md : la borne des battements manque.**
Le carnet dit « 83° au mieux, aux battements 9, 12 et 15 » ; VALIDATION aussi. RAPPORT écrit « Le mieux possible est un déficit de 83,4° », et VERROUILLAGE « elle n'annule jamais les déficits (83° au mieux) ».
- Phrases proposées : « Le mieux possible est un déficit de 83,4°, aux battements contrôlés (9, 12, 15) » ; « elle n'annule les déficits à aucun des battements contrôlés (83° au mieux) ».

**R5. Carnet, § 571 et Sources : « les trois rapports du contre-audit ».**
Il y en a désormais quatre : ajouter `calculs/x53_contre_audit_4_rapport.md`, et une ligne « Quatrième passe » au § 571.

Après versement de ce rapport, l'index comptera 34 lignes x53 et non 33.

## 2. Ce qui est vérifié

**(a) Les dix corrections de la passe 3 sont appliquées dans le carnet,** aux endroits voulus :
- titre ;
- limites 2, 6 et 7 (e) et 7 (f) ;
- § 558 : V2 (CY.1 et CZ.2, une couche), V6 (ce que le master revendique en EL), LHAASO (réserve retirée, avec sa raison) ;
- § 562 (attribution de la citation de CX.1) ;
- § 564 (0,000232 borné au rayon 2 et aux cartes centrées) ;
- § 565 à 570.

Aucune phrase du carnet ne contredit plus C1 ni C2. Le § 568 pose à l'auteur la bonne question : « de quel graphe ces triangles sont-ils comptés, en CX.2 ? »

**(b) `x53_loi_du_soutien.out` contre mes sorties.**
- Minimum : 83,42° en u = 0,5732, v = 0,9161 (volume 0,047) ; déficits +83,4°, +83,4°, −32,5°, −83,4°. Identique à `ca_c.out` (83,4240° en 0,57318 ; 0,91611).
- Contrôle C5 : les déficits ±83,4240° et −32,4654° concordent.
- C6 : les deux listes de degrés sont identiques aux miennes, aux battements 12 et 15 : grille {(7, 7), (7, 10), (10, 10)} ; diagonales {(5, 17), (5, 26), (7, 9), (7, 11), (7, 17), (7, 26), (9, 10), (10, 11), (10, 17), (10, 26)}. « Disjointes » est juste. « Une seule direction par classe » est cohérent avec ma vérification qu'un fil n'est vu qu'à une seule classe de place.
- Le minimum le long de exp(−κt) vaut 84,72° (84,8° chez le pilote, avec un pas de 0,001) : arrondi admissible.

**(c) Les quatre synthèses, lues comme par quelqu'un qui n'ouvrira pas le carnet.** Toutes disent :
- que rien n'est verrouillé : « Aucune ligne du registre ne change d'état », « Aucun verrou ne bouge », « TOE 0/7 » ;
- que la partie A est l'énoncé connu de la littérature ;
- que la géométrie de la partie B est donnée et non tirée du Blob ;
- que la partie C est une analogie sous [H] et ne juge pas la loi du master ;
- que les attentes scellées ne pouvaient pas échouer là où elles ont été jugées, et que le premier texte ignorait le Tome V298.

Seules exceptions : R1, R2 et R4. Les nombres concordent avec le carnet et les sorties : 262 144 cellules ; 0,997306, 1,002812, 0,999957 et 1,000043 ; 0,87 à 1,11 ; 13 % ; 36 à 470 ; 0,0125 ; 5,80σ, 2,32σ, 7,50σ ; 63 et 36 ; κ = 0,0176, 0,0160 et 0,1066 ; près de 160° ; +77,9°, −63,2° et −204,2° ; 0,00028.

**(d) Comptes.**
- 51 carnets ;
- 457 programmes Python sous `calculs/`, les miens compris ;
- neuf fichiers Lean ;
- 33 lignes x53 dans l'index, dont toutes les tailles en octets concordent avec les fichiers ;
- sections 556 à 571 ;
- commits des scellés 1507d2a et 0b5cc19.

**(e) Lecture d'ensemble.** Hors R3, je n'ai trouvé aucune autre erreur de fait, aucun nombre sans sortie, aucune citation inexacte. Les citations du master (CW.1, CX.1, CX.3, EL, CT.5, V248) et du corpus (X-51, C-154c) ont été vérifiées en passe 3 et n'ont pas changé.

## 3. Mémoire

Rien de nouveau à retenir.
