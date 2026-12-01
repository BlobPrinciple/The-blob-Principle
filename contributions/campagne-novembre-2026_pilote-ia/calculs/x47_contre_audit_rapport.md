# X-47 — contre-audit indépendant, premier passage

1er décembre 2026, 20 h 46. Pièces lues : programmes, scellés, sorties, bilans ; le carnet n'est pas lu. Scripts et sorties : `calculs/x47_contre_audit/`.

## 1. Erreurs et points à corriger

1. **Portes constantes comptées comme passées.** Dans `x47_conduite.py`, `porte()` (l. 83) rend « constante » et `bilan` (l. 118 et 122) ne le compte pas comme un échec. Le bilan imprime donc « toutes passent » pour le bras mélangé (L = 4 et 5) et pour le bras sans bain (L = 5), alors que les portes des motifs et de rho y sont indéfinies. ChatGPT a refusé cette lecture (troisième réponse) : le verdict est OUVERT. Le verdict de PR1 n'en change pas, puisque le bain local échoue, mais ces lignes ne peuvent pas être reprises telles quelles. `x47_conduite2.py` (l. 80 et 101) applique la même convention ; elle est pour l'instant sans effet.
2. **« Durée moyenne » fausse dans les bras à bain.** `x47_conduite.py`, l. 128, fait la moyenne des chaînes et compte 0 pour une chaîne sans décès. Imprimé : 0,250 (essai, local), 0,125 (L = 4, mélangé), 0,625 et 0,625 (L = 5). Pondéré par les décès : 1,000 ; 1,000 ; 1,167 ; 1,000. Les bras sans bain sont justes.
3. **Phrase inexacte dans le second scellé** (§ 3) : selon elle, avec le bain, « une seule composante à chaque relevé et aucun motif n'est éligible ». Or, dans l'essai, la chaîne locale 4794 a un motif éligible (premier quart) et la chaîne mélangée 4794 a un bloc à 0,99986. Le bilan de l'essai l'imprimait.
4. **Essai non déclaré dans le premier scellé.** Une sortie de travail datée de 19 h 42 contient un tour sans bain à L = 4 (graine 11, seuil 7, un relevé tous les 100 pas, 400 000 pas) : 6 identités, la plus longue présente à 2 relevés. Le scellé ne le cite pas. J'ignore s'il a été lu ; il va dans le sens de Q4.
5. **Fichier cité mais absent.** L'en-tête de `x47_upt2.c` cite « x47_identite.out », qui n'existe pas.

## 2. Ce que je confirme

- **Empreintes** des quatre textes de ChatGPT : recalculées, identiques.
- **Noyau** : lignes 9 à 78 de `x45_bain.c` contre 12 à 81 de `x47_upt.c`, identiques à l'octet (`cmp`). La boucle est celle des paliers avec reversement en tiers ; seuls diffèrent les instruments.
- **Mélange** : Fisher–Yates uniforme par classe de valence, juste après la décroissance, tous les 1 000 pas, tiré par le second générateur. Avec lambda = 0, deux tours, avec et sans mélange, sont identiques champ par champ.
- **Motif et suivi** : tétraèdre commun, chaque tétraèdre compté une fois ; 3 à 12 arêtes ; diamètre <= 3 ; Jaccard unique, mutuel, >= 1/2 ; une égalité termine l'identité ; cohorte (s − 1)/100 ; horizon à 693 intervalles (694 relevés) ; censure au relevé 1 ; cohortes 100 à 192 (L = 4) et 250 à 492 (L = 5). Aucun décalage d'un cran trouvé.
- **Départs** : même N3 de départ dans les trois bras pour chaque graine ; graines 14705 à 14708 ; un dixième du budget ; bain nul.
- **`x47_upt2.c`** : `x47_upt.c` plus des ajouts. Le second instrument ne tire rien et ne modifie que des tableaux de travail, recalculés à chaque relevé. Les fenêtres sont conformes au scellé. Dans mon essai, les champs sont identiques.
- **Portes** : conformes à Vehtari et al. 2021. Arviz 1.3.0 donne les nombres du pilote au dixième près, avec les mêmes décisions sur les 50 portes non constantes de L = 4 et L = 5.
- **Nombres** (`ca_recalcul.out`) :
  - N3 : 1 280,0 / 1 102,4 / 269,1 à L = 4 ; 2 638,5 / 2 279,3 / 468,9 à L = 5 ;
  - local / mélangé : 1,1612 et 1,1576 (paires de même graine : 1,1604 à 1,1631 et 1,1551 à 1,1592) ;
  - plus grande composante : 1,00000 avec le bain ;
  - rho : 0 dans les 48 chaînes ;
  - S : 0,0487 / 0,0637 / 0,0516 à L = 4, 0,2503 / 0,2371 / 0,1318 à L = 5 ; adéquation satisfaite.
- **Identité** : 24 chaînes sur 24 à L = 4 et à L = 5. Les 46 champs sont tous comparés, à la précision imprimée ; une altération de 0,001 est détectée.
- **Mon tour** (graine 4747, 40 millions de pas) : N3 = 1 279,6 / 1 100,5 / 269,1. Une seule composante dans 100 états tracés sur 100 de chacun des deux bras à bain. Hors protocole, en prenant pour voisinage un sommet commun : même résultat avec le bain ; sans bain, 0,968 au lieu de 0,990.
- **Scellés** : poussés à 19 h 52 min 19 s et à 20 h 11 min 03 s. L'essai part à 19 h 52 min 24 s, la production à 19 h 56 min 52 s, les fenêtres à 20 h 21 min 19 s. L'écart de L = 6 est déclaré avant le tour.

**Fragilités.**
- Le rapport local / mélangé tient par famille de départs (1,1615 / 1,1608 ; 1,1579 / 1,1572) et par moitié (1,1613 / 1,1610 ; 1,1581 / 1,1570).
- L'écart de survie n'est pas net chaîne par chaîne : S local < S mélangé dans 6 chaînes sur 8 à L = 4 (Wilcoxon, p = 0,055) et 3 sur 8 à L = 5 (p = 0,11).
- S est multiplié par cinq de L = 4 à L = 5 au même seuil : il dépend de la distance à la percolation.
- Seule la taille effective du bain total échoue : 191 (local, L = 4), 272 (sans bain, L = 4), 323 (local, L = 5). R chapeau <= 1,03 partout. Ce n'est pas un artefact du découpage : avec 250, 100 et 50 blocs, on obtient 191, 184 et 168. À l'inverse, f3 du bras local passe grâce aux 500 blocs (525, mais 381 avec 250 blocs).
- Le bain local échoue à L = 5 : PR2 et PR3 sont donc formellement OUVERTS, quel que soit L = 6.

## 3. Non contrôlé

- L = 6 et son identité.
- Le fichier versé de L = 5 avec fenêtres, pas encore dans le dépôt. J'ai lu la sortie brute, SHA-256 `42c580e8741eed736a81bf50e315f1b0c4b3f8555eb3137dd5f64ca85cc5a5b4`.
- Que la production n'ait pas été lue avant le second scellé.
- La branche des égalités : jamais exercée par les contrôles, une seule égalité en production.
- Ma lecture du protocole est la même que celle du pilote ; nos deux contrôles ne protègent pas d'une lecture fausse partagée.
