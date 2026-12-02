# X-49 — contre-audit indépendant, deuxième passage

2 décembre 2026, 21 h 19 (heure de `date`). Sans recalcul. Aucun fichier du pilote modifié ; rien de commité, poussé ni installé.

## Verdicts

**1. Les dix corrections du premier passage : appliquées.** Vu par `git status` et `git diff` :
- « bilan net nul » est remplacé dans le carnet (506.11, 510) et dans les trois synthèses par « échange nul à chaque instant ; un bilan nul sur la durée ne suffit pas » ;
- 0,75 et 1,8 à 3,0 sont rattachés au taux constant sans univers primordial ;
- Euclid DR1 est donné pour publié, sans analyse cosmologique ;
- Dovekie (4,2 → 3,2 σ) est ajouté ;
- la condition 3 est précisée ;
- l'extension de la clause de non-échappatoire est étiquetée [lecture du pilote] dans le carnet (506.2), la note E6 et le verrouillage ;
- S3 à 0,70 σ est dit « pratiquement disparu » ;
- la position du Projet est marquée « non vérifiable au laboratoire » (506.4) ;
- le LISEZ-MOI compte 423 programmes ;
- l'INDEX a neuf entrées X-49.

Une erreur de transcription : la section 513 date mon premier rapport de 21 h 14, alors qu'il porte 21 h 13.

**2. Faits nouveaux : confirmés, avec une réserve sur DES 2026.**
- (a) arXiv:2607.27410 (collaboration DESI, soumis le 29 juillet 2026) : 2,7 σ avec DESI et le fond diffus, 3,2 σ avec les supernovas. Confirmé sur le résumé, qui ne dit pas quel jeu de supernovas.
- (b) arXiv:2605.27221 (collaboration DES, 26 mai 2026) : 2,2 σ pour les sondes de DES seules, 2,3 σ en ajoutant le BAO de DESI DR2, 3,0 σ avec le fond diffus. Le 3,0 σ semble cumulatif, donc DESI inclus : une phrase ultérieure du résumé parle de la combinaison « SN + DESI BAO + CMB ». Ce point est à déclarer ; le carnet ne cite pas ce 3,0 σ. Le texte utilise DES-Dovekie. Les 3,2 σ (Pantheon+) et 3,4 σ (Union3.1) y sont dans la section II.1.2, non dans l'introduction, « with DESI DR2 BAO and different CMB combinations ».
- (c) arXiv:2511.07517 (Popovic et al., DES) : 3,2 σ, « reduced from 4.2σ ». Confirmé.

Je n'ai trouvé aucun résultat de collaboration plus récent (août à novembre 2026) sur w0wa. Ma recherche a été courte : c'est un constat, non une preuve.

**3. Lecture des conditions et de la tenue : juste pour l'état ; une phrase trop favorable ; une justification fausse.**
- **La phrase « Depuis mars 2025, les chiffres publiés ont baissé »** est vraie pour le fond diffus (3,1 → 2,7) et pour le haut de la fourchette (4,2 → 3,4). Elle est fausse pour le bas de la fourchette, qui monte : Pantheon+ passe de 2,8 à 3,2. Les chiffres de 2026 mêlent en outre des combinaisons de fond diffus différentes. « Les chiffres ont baissé » et « c'est le sens de la tenue » sont donc trop favorables à la position. Il faut dire que la fourchette s'est resserrée vers 3,2 à 3,4 σ.
- **« Avec ses supernovas à l'ancien étalonnage »** : la conclusion est juste, mais sa justification est fausse. Le carnet écrit que « cette version précède la recalibration ». Or la version 2 de arXiv:2503.06712 date du 3 février 2026, après Dovekie (novembre 2025). Le texte de cette version, que j'ai lu en partie, décrit DES-SN5YR et ne mentionne pas Dovekie. C'est cela qu'il faut écrire.
- **Le reste du tableau 508 est juste** :
  - conditions 1 et 2 non remplies ;
  - condition 3 : seuil atteint dans une combinaison de 2025, non en 2026 pour les sondes de DES seules ;
  - tenue non remplie, le biais n'expliquant qu'une part de l'écart.

**4. Section 506, points 10 et 11 : exacts. Section 513 : fidèle** à mon premier rapport, au décalage d'heure près.

**5. Citations, hygiène, états : conformes.**
- Citations : `citations49.py` donne 27 citations, 0 absente.
- Hygiène : la recherche de chemins locaux et d'identifiants ne trouve rien dans les fichiers nouveaux ou modifiés, et il n'y a aucun `__pycache__`.
- États : les lignes E6 (« En tension ») et E10 (« Ouvert ») gardent leur état, et aucun autre état ne change.

## Corrections exigées

1. Section 508, phrase « les chiffres publiés ont baissé » : dire que le chiffre avec le fond diffus baisse (3,1 → 2,7) et que la fourchette avec les supernovas se resserre (2,8–4,2 → 3,2–3,4, le bas montant). Préciser que les fonds diffus diffèrent, et retirer « c'est le sens de la tenue » ou le restreindre au fond diffus.
2. Section 508, sources : remplacer « cette version précède la recalibration » par « la version 2 (3 février 2026), postérieure à Dovekie, décrit DES-SN5YR et ne mentionne pas Dovekie ».
3. Section 508, condition 3 : ajouter le 3,0 σ de DES 2026 avec le fond diffus et dire pourquoi il ne compte pas (DESI y est vraisemblablement inclus).
4. Section 513 : 21 h 13, non 21 h 14.

## Ce qui reste à déclarer

- Les supernovas qui portent le 3,2 σ de arXiv:2607.27410 ne sont pas identifiées.
- L'inclusion de DESI dans le 3,0 σ de arXiv:2605.27221 est une inférence tirée du résumé.
- L'absence d'un résultat plus récent est un constat de recherche au 2 décembre.
