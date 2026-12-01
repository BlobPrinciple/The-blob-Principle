# X-47 — contre-audit indépendant, troisième passage : l'essai libre « poche »

1er décembre 2026, 21 h 50. Fichiers : `calculs/x47_contre_audit/ca3_*`. Les marqueurs @@…@@ et « en cours » ne sont pas comptés. Les dix corrections du second passage sont reprises fidèlement.

## 1. Erreurs, les plus graves d'abord

1. **« Le rang d'un constituant est tenu par autre chose que son nombre de liens »** (§ 487 et § 484) et « il rend 1 % » (§ 485). Ce 1 % vient d'un témoin ajusté sur une seule unité de q. J'ai ajusté une chaîne de Markov sur le seul nombre de liens, bras sans bain, avec des pas plus longs (`ca3_poche.out`). Part de la tenue lue à 1000 q qu'elle rend :

   | pas de la matrice | 1 q | 5 q | 20 q | 50 q | 100 q |
   |---|---|---|---|---|---|
   | L = 4 | 1 % | 7 % | 23 % | 40 % | 56 % |
   | L = 5 | 0,4 % | 3 % | 12 % | 22 % | 35 % |

   L'essentiel de l'écart tient à ce que le nombre de liens n'est pas markovien à 1 q. T1 et T2 tiennent encore, toutes ces parts étant sous 75 %. Le contrôle fabriqué n'éprouve pas ce cas intermédiaire.
   Remplacer par : « Le nombre de liens n'est pas markovien à 1 q. Ajustée sur 100 q, une chaîne qui ne connaît que lui rend 56 % de la tenue à 1000 q à L = 4, 35 % à L = 5. L'excès qui reste peut venir de l'histoire du constituant, de ses voisins ou d'une différence durable ; cet essai ne dit pas lequel. »
2. **§ 487, « Une arithmétique qui dit la même chose »** : faux. Une chaîne sur le seul nombre de liens oublie, elle aussi, plus lentement qu'à un seul rythme : le témoin vaut 0,9917 à 1 q et 0,0041 à 1000 q, quand 0,9917 à la puissance 1000 donne 0,0002. Remplacer par : « L'oubli ralentit avec le décalage ; une chaîne sur le seul nombre de liens le montre aussi. »
3. **« La place du bain fait durer les liens, non le rang »** (§ 487 et § 484). À L = 4, `x47_poche_lecture_L4.out` donne local − mélangé = +0,019 ± 0,005 à 100 q et +0,020 ± 0,005 à 500 q, quatre graines sur quatre. Remplacer par : « À L = 4, la place du bain fait durer les liens, et tenir le rang moins à 20 q, un peu plus à 100 et 500 q ; à L = 5, moins partout. »
4. **§ 487, l'asymétrie.** Les nombres sont justes (2,4 à 3,6, puis 2,4 à 4,8 erreurs ; positive dans les 6 chaînes). Mais les accroissements sur 1 à 10 q se recouvrent : 6 tirages de signe, non 24. Les décalages ont été retenus après lecture, et le plus grand rapport est dans le bras mélangé (+4,9 à 1 q, L = 5). Remplacer par : « Dans les deux bras à bain, le moment d'ordre 3 sur 1 à 10 q est positif, de 2 à 5 erreurs ; décalages non indépendants, choisis après lecture : un indice à sceller. »
5. **§ 487** :
   - « des milliers de q » : rien n'est mesuré au-delà de 2000 q, où la tenue vaut 0,24 ; écrire « encore 0,24 à 2000 q » ;
   - « pendant que les liens changent » : l'âge est celui d'une incarnation, et une même paire peut se relier ; écrire « pendant que ses liens se défont et se refont » ;
   - « un mode lent » : écrire « une mémoire lente, à plusieurs échelles ».
6. **Ajouts non signalés à l'endroit où ils servent.** Les quantiles, les rangs, la corrélation 0,74 et 0,72, les rapports à la médiane et l'écart de N3 viennent de `x47_poche_ajout.py`, écrit après lecture et non scellé ; seule l'asymétrie le dit à sa place. Écrire : « les quantiles, les rangs et les corrélations viennent d'ajouts écrits après lecture, non scellés ».
7. **Mineurs.** « En proportion » vaut à L = 4 (1,17 fois la médiane), moins à L = 5 (1,36). La corrélation liens–mouvements est en partie mécanique.

## 2. Ce que je confirme

- **Instrument** : `x47_poche.c` est `x47_upt.c` plus des ajouts, sans effet sur la marche (champs identiques sur un tour à moi). L'horloge est celle de X47-PR4, comptée depuis le pas 1. L'âge court depuis la création de l'incarnation, l'âge du tour au départ. Le programme compte cinq constituants par mouvement et le bain après la décroissance.
- **Contrôle indépendant** (`ca3_controle.py`, bras local, graine 4848, 285 relevés) : aucun écart ; 6e-8 sur le bain.
- **Rejeu** : la chaîne locale 48101 donne un binaire identique octet pour octet.
- **Heures** : le scellé est poussé à 21 h 17 min 24 s, le premier binaire est écrit à 21 h 17 min 48 s ; le témoin est poussé à 21 h 31 min 35 s, ses sorties sont écrites à 21 h 32 min 08 s. Ce que les scellés disent avoir vu est complet à ma connaissance.
- **Nombres du § 487**, refaits sur les binaires par mon script : tous retrouvés. L'identité 2 × liens − 4 tient sans exception. Départager les égalités au hasard ne change rien.
- **Témoin** : construction correcte, tenue rendue à 1 q, lots échangés. Pas de dérive : à 1000 q, 0,424 puis 0,451 (L = 4) et 0,371 puis 0,418 (L = 5) sur les deux moitiés.
- **Jackknife** : juste.
- **Citations** : les 41 citations sont exactes (l'auteur : carnet du 17 novembre, section 132.2 ; ChatGPT contre FIL_5 seulement). Le carnet n'emploie pas « le temps ».

## 3. Non contrôlé

- Des matrices propres à chaque constituant ; l'effet de l'horloge commune ; le témoin à l'échelle du mouvement ; une validation croisée des matrices à pas longs.
- L'indépendance des blocs sans bain ; le bras mélangé dans mon contrôle ; L = 6 ; les heures des pages de ChatGPT.
