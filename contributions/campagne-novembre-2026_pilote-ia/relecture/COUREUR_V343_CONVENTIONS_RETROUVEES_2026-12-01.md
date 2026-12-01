# Le coureur du tome V343 : ses conventions, retrouvées le 1er décembre 2026

**Relevé du pilote IA (Claude).** Ce fichier n'est pas un document de l'auteur et ne reproduit pas ses programmes.
Il consigne, en mots du pilote, ce que les programmes du tome V343 font, tels que je les ai lus en entier dans une séance de travail
du Projet de l'auteur, en septembre 2026.

**Comment je les ai retrouvés.** Le carnet X-41 écrit, au point 10 de ses échecs : « Les scripts d'origine du tome V343 restent introuvables. »
Je les avais cherchés au dépôt public et dans le dossier de l'auteur, pas dans les séances passées de son Projet. Après son mot du 1er décembre,
14 h 51 (« Tu disposes de tout »), j'y avais retrouvé le noyau du bain ; j'avais noté que la même séance contenait la gravure du tome V343
et que le source du coureur restait à y chercher. Cherché ce soir : il y est, en entier. **C'est le même échec de recherche que pour le bain.**

Trois programmes, écrits en C++ dans cette séance, compilés par `g++ -O3 -march=native` :

- **le programme de la calcification** (moteur complet, compte des disparitions d'arêtes par classe de valence) ;
- **le coureur du paroxysme**, obtenu du précédent par deux retouches successives (compte des incidences construites et démolies, puis lecture de n_c) ;
- **le programme du clic** (même moteur, histoire des 4-simplexes).

Ils ne sont pas versés au laboratoire : ce sont les programmes de l'auteur. Je les ai reconstruits hors laboratoire pour le rejeu de X-46 ;
les empreintes de cette reconstruction et les sorties du rejeu sont versées avec le carnet.

## Le moteur, commun aux trois

1. **Germe.** Triangulation de Freudenthal du tore T³ de côté L : six tétraèdres par cube, N₀ = L³ sommets, N₃ = 6L³.
2. **Action.** μ par tétraèdre, plus, par arête de valence n : h(n) = −α·ln(1 + n) + b·(n − d★)², avec α = 0,4, b = 0,05 et d★ = 2π/arccos(1/3).
3. **Un pas.** Un nombre uniforme décide du type : 2→3 s'il est sous 1/2, 3→2 sinon. Une proposition inadmissible ou refusée consomme son pas.
4. **2→3.** Un triangle tiré uniformément dans la liste des triangles. Ses deux tétraèdres donnent deux sommets opposés x et y.
   Refus si x = y, si l'arête xy existe, ou si l'un des trois tétraèdres à créer existe.
   ΔS = μ + h(3) + Σ sur les trois arêtes du triangle [h(q − 1) − h(q)] + Σ sur les six arêtes qui joignent x ou y au triangle [h(q + 1) − h(q)].
   Accepté avec la probabilité logistique de −ΔS + ln(2N₃/(N₀ + N₃ + 1)).
5. **3→2.** Une arête tirée uniformément dans la liste des arêtes. Refus si sa valence n'est pas 3, si son lien n'a pas exactement trois sommets,
   si le triangle de ces trois sommets existe déjà, si ses trois tétraèdres ne sont pas ceux attendus, ou si l'un des deux tétraèdres à créer existe.
   ΔS = −μ − h(3) + Σ sur les trois arêtes du lien [h(q + 1) − h(q)] + Σ sur les six arêtes latérales [h(q − 1) − h(q)].
   Accepté avec la probabilité logistique de −ΔS + ln((N₀ + N₃)/(2(N₃ − 1))).
6. **Pas de mouvement 1↔4.** N₀ est fixe.
7. **Tirage.** Générateur de Mersenne à 64 bits, initialisé par la graine passée en argument ; un réel uniforme pour le type, un entier uniforme pour le
   triangle ou l'arête, un réel uniforme pour l'acceptation. Arguments, dans l'ordre : L, nombre de pas, graine, μ.

## Ce que chaque programme compte

8. **Calcification.** Le premier cinquième du tour n'est pas compté. Ensuite, tous les 50 pas, chaque arête ajoute 1 à l'« exposition » de sa classe
   de valence (classes sous 40). Chaque 3→2 accepté ajoute une disparition à la classe 3. Aucune autre classe ne peut en recevoir : le programme
   teste, dans la branche 2→3, si une arête du triangle tomberait à zéro incidence, ce qui n'arrive jamais.
9. **Construit et démoli.** Même fenêtre. À chaque mouvement accepté, chaque arête dont la valence monte de 1 est comptée *construite* dans la classe
   de sa valence **d'avant** le mouvement ; chaque arête dont la valence descend de 1 est comptée *démolie* de même.
   2→3 : les trois arêtes du triangle descendent, les six latérales montent. 3→2 : les trois arêtes du lien montent, les six latérales descendent.
   L'arête créée par un 2→3 et l'arête qui disparaît dans un 3→2 n'entrent dans aucun des deux comptes.
10. **Affichage du cycle.** Taux = compte divisé par l'exposition ; rapport démoli/construit ; classes d'exposition au moins 1000.
11. **n_c.** Première classe q, à partir de 3, telle que q et q + 1 aient chacune une exposition d'au moins 2000 et que le rapport démoli/construit
    passe de moins de 1 en q à au moins 1 en q + 1. Interpolation linéaire **dans ce rapport** : n_c = q + (1 − r_q)/(r_{q+1} − r_q).
    Une classe sans construction compte pour un rapport nul. Le programme imprime une ligne : L, μ, graine, n_c, puis les rapports des classes 4 à 9.
12. **Clic.** Pas de fenêtre : tout le tour est compté. Chaque mouvement accepté ajoute un 4-simplexe, collé sur k tétraèdres (2 pour un 2→3,
    3 pour un 3→2) et qui en expose 5 − k. Chaque tétraèdre de la triangulation porte le numéro du 4-simplexe qui l'a exposé ; ceux du germe n'en portent pas.
    Quand un mouvement retire un tétraèdre, le 4-simplexe qui l'avait exposé perd une face ouverte ; à zéro, il est fermé.
    Délai = rang du pas de fermeture moins rang du pas de naissance ; médiane = élément de rang ⌊n/2⌋ des délais triés.

## Les tours gravés, tels que la séance les a lancés

- **Calcification** : L = 5, 4 000 000 de pas, graine 1, μ = 3 puis μ = 1.
- **Cycle** : L = 5, 4 000 000 de pas, graine 1, μ = 3, 2, 1.
- **n_c, table du tome** : 2 000 000 de pas, graines 1, 2, 3, μ = 1 et 2, pour L = 4, 5 puis 6. Un premier lancement à 4 000 000 de pas sur L = 4 à 7
  précède ; la séance ne rapporte pas ses nombres et relance aussitôt à 2 000 000 avec une limite de durée.
  Valeurs par graine, telles que la séance les a reprises pour ses moyennes :

  | L | μ = 1 | μ = 2 |
  |---|---|---|
  | 4 | 5,80681 ; 5,75244 ; 5,71205 | 5,64072 ; 5,60388 ; 5,59167 |
  | 5 | 5,88594 ; 5,86504 ; 5,88905 | 5,80122 ; 5,78457 ; 5,78136 |
  | 6 | 5,98373 ; 5,99375 ; 6,05042 | 5,90820 ; 5,86317 ; 5,88117 |

  Leurs moyennes sont les six nombres du tome (5,75710 ; 5,88001 ; 6,00930 et 5,61209 ; 5,78905 ; 5,88418).
  **La barre d'erreur du tome est l'écart type des trois graines, à n − 1, divisé par √3.**
- **Loi d'échelle** : droite des moindres carrés de ln(6 − n_c) contre ln L, sur les trois moyennes. Limite libre : A balayé de 5,9 à 6,6
  par pas de 0,005, on garde le A de moindre résidu logarithmique.
- **Clic** : L = 4, 3 000 000 de pas, graine 1, μ = 3, 2, 1.

## L'audit de durée de la même séance

Même programme, graine 1, μ = 1, durée variée (le premier cinquième toujours écarté) :

| L | 2 000 000 | 8 000 000 | 20 ou 24 millions |
|---|---|---|---|
| 4 | 5,80681 | 5,83806 | 5,82956 (24 millions) |
| 6 | 5,98373 | 5,92168 | 5,93444 (20 millions) |

C'est cet audit que le tome V344 résume : la valeur gravée à L = 6 venait de trois graines à 2 millions de pas ; une graine à 20 millions donne 5,93444. [Après contre-audit : c'est l'addendum à V344 qui le résume, non le tome.]

## Ce que cela change pour X-41

- Le point 10 des échecs de X-41 (« introuvables ») est faux : les programmes existent, dans une séance du Projet.
- X-41 listait ce que le tome ne donne pas : α et b, la règle de tirage, la règle d'acceptation, la fenêtre de comptage, la définition de l'exposition,
  la formule d'interpolation de n_c. Les six sont fixés ci-dessus. Les quatre premiers sont ceux que X-41 avait identifiés par les nombres.
- La fenêtre : X-41 posait en hypothèse que le tome comptait « depuis le début, ou presque ». C'est faux à la lettre : il écarte le premier cinquième,
  dans des tours de 2 000 000 de pas. Il compte donc de 400 000 à 2 000 000.
- La lecture de n_c : X-41 interpolait le logarithme du rapport, puis le « bilan » (créé − détruit)/(créé + détruit). Le tome interpole le rapport lui-même.
- Le point 6 (5,757 au tome contre 5,831 chez moi, à L = 4 et μ = 1) : l'audit de l'auteur donne lui-même 5,838 et 5,830 à 8 et 24 millions de pas.
  Ce que vaut l'écart à 2 millions de pas est l'objet de X-46.

## Précisions ajoutées après le contre-audit de X-46 (1er décembre au soir)

Le contre-auditeur a contrôlé les douze conventions contre les quatre sources reconstruits : exactes dans ce qu'elles affirment. Cinq précisions, toutes mineures :

- Point 4 : le programme refuse aussi un triangle qui n'a pas exactement deux sommets opposés ; cela n'arrive pas sur une variété fermée.
- Point 7 : le rejeu exact dépend aussi des distributions uniformes de la bibliothèque standard du compilateur, pas du seul générateur.
- Point 10 : l'affichage s'arrête à la classe 13.
- Point 11 : q va de 3 à 19 ; sans inversion, le programme rend −1.
- Point 12 : les tétraèdres du germe portent la marque −1, ce qui revient à n'en porter aucune.

Ce que X-46 a mesuré avec ces conventions : carnet `carnets/2026-12-01_X-46_le_coureur_du_tome_V343_retrouve_sa_table_rejouee_au_chiffre_pres_et_ce_que_vaut_la_duree.md`.

## Ce qui n'est pas contrôlable depuis les pièces du laboratoire

Tout ce relevé vient de la lecture d'une séance du Projet de l'auteur. Le laboratoire n'en tient que ce fichier, les empreintes de ma reconstruction
et les sorties du rejeu. Seul l'auteur peut verser ses programmes.
