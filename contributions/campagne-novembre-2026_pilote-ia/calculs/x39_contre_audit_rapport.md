# Contre-audit de X-39 (premier jet)

Sous-agent Claude, sans accès au raisonnement du pilote. Code écrit à neuf, en Python pur : `x39_contre_audit/ca39.py` et ses sorties.

## Verdict

1. Tous les nombres refaits sont retrouvés ; les verdicts de la section 409 sont exacts.
2. Une phrase de T43 (c) est fausse telle qu'écrite ; Q5 s'écarte du texte scellé sans le dire.
3. La section 410 fait dire à l'armature et au livre plus qu'ils ne disent, sur t₁ surtout.

## Faux

- **T43 (c), seconde phrase, dans le carnet comme dans la prédiction.** Prenons x = e₀ et y = e₀″ = (−1, 1, 1, 1, 1). Aucun n'est l'ancêtre de l'autre, mais e₀ naît au départ de toute réalisation « qui part de R » : l'ordre inverse est impossible. Il faut x et y hors de R, ce que la preuve suppose sans le dire. La population scellée contient 895 couples de ce type, un membre de R et un constituant hors de R, sans ascendance.
- **Écart non déclaré.** Q5 tire hors de R (985 constituants), alors que le texte scellé dit « à cinq pas au plus », ce qui inclut R.

## Troué

- **T42 (c).** « Hauteur 1 pour un membre, au moins 3 sinon » demande aussi le lemme B.
- **T42 (b).** Le critère causal de de Sitter (⟨X, Y⟩ ≥ 1) est juste, mais il est admis hors de (K1) à (K4), et l'étiquette ne le dit pas.
- **T43 (b).** L'étiquette dit « sous (K1) et (K2) ». Or l'égalité vient de T7 de X-29, qui repose sur (C2 bis) et (C3 bis), des faits admis que X-38 ne redémontre pas.
- **T43 (c).** Les histoires « une naissance à la fois » contredisent (A3), « partout en même temps », que X-38 emploie. Sous la règle où toutes les cellules enfantent, l'ordre est fixé. La dépendance de l'ordre envers l'histoire n'est donc démontrée que hors de (A3), et ce n'est pas déclaré.

## Trop fort

- **Section 410 : « la forme que l'armature donne à t₁ ».** La Définition 3.5 (lignes 743-744) pose t₁(C) = k = |V| − 1 : un compte global de la configuration, et non un objet de tuile. Le livre (lignes 481-487) dit de t₁ : « Il compte », « Avant tel acte, il y avait moins de points ». Le carnet attache « compteur d'événements » à l'ascendance, qui est un ordre. Il ne cite pas cette définition, et l'affirmation n'est pas scellée.
- **Point 7 de la section 403.** Il tait que l'armature (II.4, « sur Ω⁰ ») et le master (XXIV.5) placent t₀ au point, et non dans le tissu achevé.
- **« ses poches ne partagent aucune horloge », sous le temps 1.** Dans le livre (lignes 2245-2252), les poches sont des régions de matière « à des heures différentes du même cycle ». Faire d'une poche une tuile est une lecture non déclarée.
- **« 12 à 18 % des paires ».** Le nombre dépend de l'échantillon : à un pas, 17,7 % sur les 990 constituants à cinq pas, contre 12,2 % sur 300. Seules quatre tuiles sont mesurées.
- **« chacun est le premier pour une tuile ».** Il est à égalité avec quatre autres.
- **Fermeture.** L'auteur demande le taux de fermeture des K₄ ; le carnet compte des liens. Chaque lien de fermeture ajoute exactement trois K₄ (30, 90, 450, 1 890, 7 290 aux paliers 2 à 6) : le rapport passerait de 0,44 à 1,33. Ce choix n'est pas déclaré, et la citation du protocole coupe « cinq tailles, vingt graines ».

## Contrôlé sans y trouver de trou

- T42 (a) : P_σ et la conjugaison des retournements, l'échange de deux constituants liés par w P_τ w⁻¹, la conclusion conditionnée à l'invariance.
- Le calcul de T42 (b).
- La construction de T42 (c).
- T43 (a), l'induction de T43 (b), la première phrase de T43 (c), et sa construction pour x et y hors de R.
- T43 (d) : la tuile la plus proche est unique, et c'est bien T(x).
- Les citations de la section 404 sont mot pour mot.
- L'empreinte SHA-256 de la prédiction.
- La définition de la fermeture : liens = liens de départ + 4 × naissances + fermetures, partout.

## Mes nombres

| Point | Obtenu |
|---|---|
| Q1 | 4 000 essais, 0 exception ; 250 paires liées, symétrie construite par réflexions, 250 conformes |
| Q3 | 3 940, 0 exception (parcours en largeur depuis R′) |
| Q4 | paliers 1 à 6 : 7 285, palier = ρ, h ≥ 1 + 2ρ |
| Q5 | 150 paires hors de R, 0 exception ; 5 ancêtres au plus (test peu profond) |
| Q6 | 12,24 ; 16,54 ; 18,27 ; 17,97 % |
| Q9 | 0, 10, 30, 150, 630, 2 430 ; liens recomptés : 32 400 |
| Q7 (ma règle de T35, 20 tirages, 13 générations) | N exact ; première fermeture à la génération 5 ; cumul sur N de 0,114 à 0,130 à la génération 12 ; taux de 0,115 à 0,131 aux générations 8 à 13 |
| Q8 | sorties du pilote : pente 0,557, R² 0,99999 ; mes tirages : facteur 1,745 ; règle où toutes les cellules enfantent : exposant 0,43 environ |

## Non contrôlé

- Les comptes du registre et la règle de X-33.
- La date du 23 juillet et le commit.
- Rideout et Sorkin, et X-37.
- L'ordre des naissances sous des règles synchrones.
- Les graines exactes du pilote.
