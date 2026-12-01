# X-47 — contre-audit indépendant, quatrième passage : L = 6, verdicts, témoin à l'échelle du mouvement

Écrit le 1er décembre 2026 à 22 h 26 min (heure lue par `date` au moment de l'écriture). Fichiers : `calculs/x47_contre_audit/ca4_*`.
Les corrections du troisième passage sont reprises (§ 477 échec 17, 484, 485, 486, 487 : tableau des matrices à pas longs, « Ma conclusion était trop forte »).

## 1. Erreurs

1. **§ 481, « L'écart de L = 6 vient de l'horloge »** : « la demi-vie des amas est la même dans les deux bras : 0,176 contre 0,178 à L = 6, 0,162 contre 0,174 à L = 5, 0,147 contre 0,171 à L = 4 ». Avec une erreur entre chaînes (`ca4_L6.out`), cela n'est vrai qu'à L = 6 :

   | taille | bras local | bras mélangé | lecture |
   |---|---|---|---|
   | L = 6 | 0,176 ± 0,002 | 0,178 ± 0,003 | égalité à l'erreur près |
   | L = 5 | 0,163 ± 0,001 | 0,174 ± 0,003 | local plus court, environ 3,5 erreurs |
   | L = 4 | 0,147 ± 0,002 | 0,171 ± 0,004 | local plus court, environ 5 erreurs |

   Remplacer par : « À L = 6, comptée en changements par arête, la demi-vie est la même dans les deux bras (0,176 ± 0,002 contre 0,178 ± 0,003) : l'avantage du bras local en pas s'accorde avec son horloge plus lente. À L = 4 et 5, elle est plus courte dans le bras local. » Au § 481, « où il s'explique par l'horloge » devient « où il s'accorde avec l'horloge ».
2. **§ 487, « L'écart d'échelle ne renverse rien »**. Le paragraphe suivant montre le contraire avec des pas plus longs : 23 % à 56 % de la tenue rendue à L = 4. Remplacer par : « À l'échelle du mouvement comme à une unité de q, le témoin rend moins de 1 % de la tenue à 1000 q ; ajusté sur des pas plus longs, il en rend davantage (tableau suivant). »

## 2. Ce que je confirme

- **L = 6, refait par mon script** (`ca4_L6.py`) : la sortie versée est identique à la sortie brute.
  - N3 : 3 407,7 / 2 850,8 / 764,7. Local / mélangé : 1,1953 ± 0,0005, paires de 1,1937 à 1,1978. Mélangé / sans bain : 3,728. Part de l'écart : 21,07 %.
  - ρ = 0 dans les 24 chaînes. Identités : 28, 28 et 272 430 ; la plus longue dure 1, 1 et 5 relevés ; 261 362 identités ne sont vues qu'une fois.
  - Plus grande composante : 1,00000, 1,00000 et 0,942. Arêtes de valence >= 7 : 1 085 (30,0 %), 885 (28,8 %), 138 (14,0 %). Bain par arête : 0,28. Voisins : 34.
- **Portes à L = 6** : celles du bain total valent 1 400, 1 156 et 998 (arviz identique). Toutes les portes de X47-PR2 passent dans les deux bras à bain. Les motifs et ρ restent constants : ces portes sont indéfinies.
- **X47-PR2 à L = 6** : naissances 6 365 et 6 323, survivants 2 386 et 2 129, S = 0,375 et 0,337, rapport 1,11, écart +0,038 ± 0,007. Le bras local l'emporte dans 8 chaînes sur 8 (Wilcoxon, p = 0,008) : « positif et net » est juste. Demi-vies : 702 et 607 pas ; une arête change toutes les 3 981 et 3 421 pas.
- **Autres nombres** : « 4 320 000 relevés » et « 77 amas éligibles » sont justes (dont 3 censurés au premier relevé). « 0,344 après 755 pas » est juste. Les marges 0,058 et 0,095 sont justes. Tous les nombres de L = 6 du carnet sont justes et bien arrondis.
- **Verdicts** : ils sont fidèles aux textes scellés. PR1 reste OUVERT (portes indéfinies ; rapport L = 6 / L = 5 égal à 0/0). PR2 : une inégalité tombe à L = 6, adéquation et portes satisfaites, donc FAIL par le texte de ChatGPT ; OUVERT reste le verdict formel d'ensemble. PR3 : OUVERT par L = 5. Les 52 citations sont retrouvées, dont celles de la dixième réponse (contre FIL_5).
- **Témoin à l'échelle du mouvement** (`ca4_temoin_mouvement.out`) :
  - Construction conforme : seuls les deux sommets opposés gagnent ou perdent un lien ; durée passée à k ; générateur de naissance et de mort ; exponentielle exacte.
  - Relevés rejoués identiques à l'octet (`cmp`) ; 0 écart sur les lignes PV.
  - Nombres du carnet justes : 0,7 % et 0,8 % ; 0,003 contre 0,445 et 0,410 ; T6 vaut 0,989 contre 0,992 et 0,988 contre 0,991.
  - Heures : le scellé est commité à 21 h 44 min 56 s et poussé à 21 h 44 min 59 s ; le journal de L = 4 est créé à 21 h 44 min 59 s, celui de L = 5 à 21 h 45 min 30 s. Le scellé précède donc le calcul, de trois secondes.
- **Heures du carnet et du fil** : cohérentes avec les fichiers. Le carnet n'emploie pas « le temps ». L'échec 9 dit honnêtement que l'identité n'est pas rejouée à L = 6.

## 3. Non contrôlé

- Le tour de contrôle de la graine 71 que cite le scellé `93ebe53` : sa sortie n'est pas versée.
- L'identité entre les deux programmes à L = 6 (non rejouée).
- Les heures des pages de ChatGPT.
