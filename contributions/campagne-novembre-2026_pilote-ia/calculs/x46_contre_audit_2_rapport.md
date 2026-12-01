# X-46 — Second contre-audit (section 474, corrections du premier passage)

1er décembre 2026. Scripts et sorties : `calculs/x46_contre_audit_2/`. Calcul : environ 2 min 30 s.

## 1. À corriger

**1. « son hypothèse tient sur mes 216 tours » (section 474 ; même nombre dans FIL_5).** Seule la durée la plus longue sert : 144 + 36 = 180 tours (`ca2_nombres.out` §3). Écrire « sur 180 de mes tours ».

**2. Section 472 : « ce sont donc les populations des classes de valence qui ne sont pas encore en place, alors que la valence moyenne ne bouge presque plus (de 0,003 à L = 4, μ = 1) ».** La valence moyenne bouge de +0,040 à (5, 2) et de +0,091 à (6, 2), où le sommet se déplace de 0,098 (`ca2_nombres.out` §2 ; `ca_bilan.out` §3).
Proposé : « Le déplacement du sommet tient surtout aux expositions ; la valence moyenne bouge peu à L = 4 (0,003 à μ = 1), mais de 0,09 à (L = 6, μ = 2). »
Le registre (section 4) va plus loin, sans statut : « Ce qui tarde à se mettre en place, ce sont les populations des classes de valence. » Proposé : « Le déplacement du sommet tient surtout aux expositions (94 à 132 %, tours non appariés) ; la cause reste une hypothèse. »

**3. Le mur : marque de X-40, registre, section 474.** Le contrôle porte sur le seul départ à six constituants (`depart6`), pas sur R, et s'arrête à douze constituants. Les brins de X-40 en comptent 714 à 737 (X-40, ligne 183). « Pas plus de deux brins » repose donc sur la preuve de ChatGPT, non certifiée.
- Le registre l'écrit comme un fait. Proposé : « [X-46 : ChatGPT énonce, preuve non certifiée, que sans anneau fermé le graphe dual des tuiles est un arbre à squelette en chemin, d'où pas plus de deux brins ; éprouvé sans exception sur 4 909 états jusqu'à douze constituants, depuis le départ à six ; pourquoi deux, non établi.] »
- La marque de X-40 : écrire « qu'il note [T] » et ajouter « preuve non certifiée ; R non éprouvé ».
- Section 474 : écrire « Si sa preuve est juste, cela dit pourquoi… ».

**4. Section 474 : « Les deux empreintes, recalculées sur les octets de sa page ».** Le script versé ne calcule que la première, sur un texte recopié dans le script. La seconde n'a aucun calcul versé. Je recalcule les deux sur les octets de FIL_5 : 728 et 1 008 octets, une ligne, empreintes identiques (§7). Écrire « recalculées sur la copie versée dans FIL_5 ».

**5. Heure.** FIL_5 dit la seconde réponse « lue à 19 h 21 ». Or le fichier, non versé, a été modifié pour la dernière fois à 19 h 19 min 52 s. Heure peut-être écrite en avance : à vérifier.

**6. Section 475, « Chaque nombre des tables de la section 472, sauf un ».** La section 472 contient maintenant des tables que le premier contre-audit n'a pas vues. Écrire « des trois tables de n_c de la première version ».

**7. Section 471 et marque de l'échec 10 de X-41, « les nombres des sections 3, 4 et 6 ».** La section 4 du tome contient aussi la pente et l'exposant, de l'arithmétique, et la liste de L = 5, que le rejeu ne rend pas (classe 12 sautée). Écrire « les nombres de la calcification, de la table de n_c et du clic », comme le registre.

**8. Marque de X-42, « La pente lue n'est pas un minorant ».** Écrire « pas forcément ». Un relèvement multiplicatif laisse la pente à 0,49031 ; un relèvement croissant la monte à 0,50890 (§4). « Fausse » est juste comme implication générale.

**9. Points mineurs.**
- Les « sept nombres au millionième » : trois ne sont donnés qu'à 10⁻⁵.
- `cle_et_seuil.py` écrit « à 0,00001 près », avec une tolérance de 1,5·10⁻⁵ ; l'écart exact vaut 1,2·10⁻⁵ à (4, 2). L'explication par les écarts types arrondis est confirmée.
- `x46_rejeu_lecture.py` ne contrôle que les totaux : sans le clic à μ = 1 mais avec celui de μ = 2 en double, il rend « R TIENT » (`ca2_lecture_tronquee.out`). Toute troncature est en revanche refusée.
- La clause M3 du script versé ignore les liens de coordination nulle.
- FIL_5 : « temps propre », au singulier défini (vocabulaire).

## 2. Confirmé

- **Le premier contre-audit :** ses vingt points et ses précisions a à f sont repris fidèlement. `x46_ajout_pente.py` et sa sortie portent 7,5 %. Sept altérations éprouvées : aucune troncature ne passe.
- **Les nombres des sections 469 à 475**, tables comprises, retrouvés dans les sorties versées ou dans `ca_bilan.out`. Les arrondis sont justes. Les colonnes du tissu sont recalculées à part.
- **La décomposition du sommet :** c'est la moyenne des deux ordres d'échange, qui diffèrent de 0,003 au plus ; elle est bien définie. Ses nombres se retrouvent.
- **Les calculs de ChatGPT :** ses sept nombres, ses quatre pentes et ses six seuils se retrouvent. La plus grande clé à L = 6 vaut 2 146 455 719, sous 2³¹, et la collision à L = 7 se retrouve.
- **Le mur, relancé :** sortie identique hors durée. Mon recompte jusqu'à douze constituants donne 1, 8, 56, 204, 552, 1 152 et 2 940 états, 4 909 sans anneau, et aucun défaut à M2, M3 et M4. Les 725 états reconstruits dans un autre ordre sont identiques. Réserve : j'avais lu sa boucle, et j'utilise son modèle `x40_etages`.
- **Les citations :** les dix-neuf sont exactes (`ca2_citations.out`).
- **Les marques :** toutes sont en place, et leurs nombres sont ceux des sorties.
- **Les heures des commits :** exactes.

## 3. Non contrôlé

- la page de ChatGPT et ses citations ;
- son code d'énumération : l'accord sur 2 940 n'est peut-être pas indépendant ;
- ses preuves ;
- la séance de septembre ;
- les heures 18 h 25 et 19 h 21 ;
- le lancement du test du sommet après sa poussée : seule l'heure du fichier en témoigne.
