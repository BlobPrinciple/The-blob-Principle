# X-51 — contre-audit indépendant, deuxième passage

7 décembre 2026, 18 h 36 (heure de `date`). Lecture seule, sans recalcul. Objet : le carnet corrigé, la section 1 bis du fichier Lean et les quatre textes de synthèse du commit 31cf176. Aucun fichier du pilote n'a été modifié.

## Ce qui est fidèle

- **Les quatorze corrections et les quatre déclarations** sont reprises fidèlement, en particulier :
  - section 529 : les points 1, 2, 6, 10, 13 et 14 ;
  - section 534 : la lecture corrigée de R3 ;
  - section 535 : le corollaire dans ses deux branches, les faits (i) et (ii), les preuves des points 1 et 3, ce qui est « acquis par construction » et la « Portée » ;
  - section 539 : les lignes U9 et U10.
- **« Fausse pour q = 0,2 sur les quatre tirages »** (écart de U8) est exact : 18, puis 21, 23 et 15, pour 10 au plus annoncé. U7 pour q = 0,05 est faux sur les quatre tirages : 0,90, puis 0,90, 0,82 et 0,90.
- **Le décompte des synthèses est exact** :
  - cinq attentes fausses en tout ou en partie : U2, U3, U4, U7 et U8 ;
  - trois clauses qui dépendent du tirage : U7 pour 20 %, U8 pour 5 % et pour 50 % ;
  - deux attentes non éprouvées telles que scellées : U9 et U10.
- **Lean, section 1 bis.**
  - `lies` dit bien l'héritage intégral : deux porteurs sont liés s'ils sont sœurs (même mère, choix différents) ou si leurs mères l'étaient, et le porteur d'origine n'est lié à rien.
  - Les énoncés disent ce que leur fait dire le tableau de 536. Les axiomes déclarés sont ceux de `controle.out`.
  - Dix-huit énoncés modifiés renvoient le code 1.

## Corrections, de la plus grave à la moins grave

**1. RAPPORT.md (« Refait par le contre-audit et par Dot, chacun avec son code ») et VALIDATION (« Le contre-audit et Dot, l'agent de l'auteur, l'ont refait chacun avec son propre code »).**
- Ce qui est faux : la reproduction de Dot n'est vérifiée par personne. Le carnet (537) la rapporte « sans avoir refait ses nombres ».
- Correction : « Refait par le contre-audit avec son propre code ; Dot dit l'avoir refait avec le sien (non vérifié). »

**2. Section 538 : « Si la règle retenue ici (un liant tient d'autant plus qu'il a de structure autour de lui, et la poussée l'use d'une unité par battement) est celle de l'auteur, la cadence 6, 4, 8 est la sienne ».**
- Ce qui est trop fort : une règle seulement monotone (plus de structure, plus de solidité) ne fixe pas les durées 6, 4 et 8. Il faut en plus que la solidité soit exactement le soutien, avec une unité par fil (a = 1) et non une par porteur. Ce sont deux choix du pilote.
- Correction : « Si l'auteur pose que la solidité d'un liant est exactement le nombre de triangles autour de lui, et que la poussée l'use d'une unité par battement, les durées 6, 4, 8 suivent ; une règle seulement monotone ne les fixe pas. C'est à lui de le dire. »

**3. Section 535, « Lecture du pilote [H], précisée par Dot ».**
- Phrases visées : « Si le soutien reste borné, le fil finit par céder » et « C'est la phrase de l'auteur sur la lumière qui durcit et la tension qui effrite ».
- Ce qui est faux : avec un bain qui ajoute une réserve, un soutien borné n'entraîne pas que le fil cède. C'est la solidité totale qui doit rester bornée. La seconde phrase affirme une identité que rien ne calcule.
- Correction : « Si la solidité totale reste bornée, le fil finit par céder ; si le bain la relève sans borne, le blocage peut durer. Cela pourrait traduire la phrase de l'auteur sur la lumière qui durcit et la tension qui effrite ; rien n'en est calculé ici. »

**4. VERROUILLAGE (« aucune loi qui fixe une solidité finie »), crochet de VALIDATION et ligne « le plus récent » du LISEZ-MOI (« aucune loi de solidité finie ne bloque le tissu pour toujours »).**
- Ce qui manque : l'hypothèse « fixée une fois, au moment où toutes les cellules du fil le désignent ». Sans elle, la phrase contredit la limite dite par Dot : une solidité finie à chaque instant, relevée par le bain, peut bloquer le fil.
- Correction : « aucune loi qui fixe une fois pour chaque fil une solidité finie ne bloque le tissu pour toujours », comme dans le RAPPORT et le carnet.

**5. Section 536 et point 12 de 529 : ce qui reste hors du fichier Lean n'est pas tout dit.**
- Le type `Porteur` (listes de longueur g) pose la mitose « tous ensemble ». La définition de `lies` pose qu'aucun lien ne se rompt.
- `tous_lies` montre de plus qu'avec l'héritage intégral le graphe est complet à toute génération : 8 porteurs tous liés à la génération 3, 16 à la génération 4, et ainsi de suite. Ce n'est pas un tissu de tétraèdres au-delà de la génération 2.
- Le passage du premier tétraèdre à la trame 3-2-1 est un changement de règle qui n'est pas dans le fichier.
- Correction, à ajouter en 536 : « La mitose synchrone et l'absence de rupture sont posées par les définitions ; sous l'héritage intégral, le graphe reste complet à toute génération (tous_lies) : le passage du premier tétraèdre à la trame est un changement de règle, hors du fichier. »

**6. VERROUILLAGE : « pas de dimension finie sans rupture de contact » parmi les étapes vérifiées par Lean.**
- Ce qui manque : Lean vérifie l'énoncé abstrait, mais le lien entre le compte et le tissu de contact reste sur le papier.
- Correction : ajouter « (énoncé abstrait ; son application au tissu de contact reste sur le papier) ».

**7. Section 535, point 2 : « le niveau minimal du tissu monte dès que tout fil pleinement désigné finit par céder ».**
- Correction : remplacer « dès que » par « pourvu que » (c'est une condition, non un instant).

**8. Section 541.**
- Le verdict résumé omet ma deuxième ligne : la « Portée », la lecture de R3 et la section 538 allaient au-delà de l'établi ; R3 n'obtient pas la phrase de l'auteur ; Lean ne vérifiait que l'arithmétique.
- « Elle n'a relu ni le texte corrigé de ce carnet, ni la section 1 bis » n'est plus vrai : il faut citer ce deuxième passage (`calculs/x51_contre_audit_2_rapport.md`).

## Non contrôlé dans ce passage

- Les heures du point 14 de 529 (message à l'auteur).
- Les sections 530, 537 et 540.
- Aucun recalcul n'a été fait.
