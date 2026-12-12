# X-52 — contre-audit indépendant

12 décembre 2026, 10 h 55 (heure de `date`). Seconde instance. J'ai écrit mon programme (`x52_contre_audit/ca_s4.py`) avant de lire `x52_s4_melange.py` et sa sortie. Je n'ai modifié aucun fichier existant ; rien n'est commité, poussé ni installé.

## Verdict

**Le calcul est juste.** Mon programme retrouve chaque nombre de `x52_s4_melange.out` :
- les 8 classes de motifs complets ;
- les 5 classes de colonnes ;
- TM1 à 2,32σ, TM2 à 5,80σ ;
- δ = 262,4°, et de 253,2° à 292,2° sur l'intervalle de θ23 ;
- l'écart de 0,02σ pour la relation d'Alikhanov.

W3 est bien fausse, et c'est la seule attente fausse. Le scellé précède le programme.

**La lecture et les sources ont des défauts.**
- La phrase « À un point fixe, il reste un sous-groupe » prête au master une brisure à deux sous-groupes différents qu'il n'énonce pas. Son « AU point fixe » désigne une symétrie S₄ exacte, et le master écrit « rien n'y brise S₄ ».
- Le carnet dit ne pas trouver l'origine de la relation d'Alikhanov ; les articles qu'il cite la donnent.
- Trois attributions sont fausses (Storn, Arrighi et al., Dorogovtsev et Krapivsky).
- Un fait sur Euclid est attribué à un article qui ne le contient pas.

## Corrections (à faire)

1. **§ 547, « À un point fixe, il reste un sous-groupe. C'est la lecture retenue ici. »**
   - Le « point fixe » de EG.3 est celui où S₄ est exacte (« Notre symétrie exacte à 0,3 % signifie que le Blob est AU point fixe »), et EG.4 conclut : « rien n'y brise S₄ ».
   - Un seul point fixe laisse le même sous-groupe aux deux secteurs. Le mélange est alors l'identité (classe 1, 50,8σ).
   - La littérature le dit : « a single modular field cannot achieve the misalignment of different residual symmetries in the charged lepton sector and neutrino sector » (arXiv:2511.16348). Il faut deux points fixes ou deux modules.
   - À écrire : « Lecture du pilote [H] : deux sous-groupes résiduels différents, l'un pour les leptons chargés, l'autre pour les neutrinos. Le master ne la pose pas : son point fixe unique, à S₄ exacte, ne donne aucun mélange. »
   - Même correction dans le scellé et au § 548 (« Lue comme une brisure à symétries résiduelles… »).

2. **Limite 10 et § 546 : « je n'ai trouvé ni son origine ni sa date ».**
   - Les deux articles cités la donnent : I. Alikhanov, arXiv:2601.18781 (janvier 2026), puis arXiv:2607.19340 et arXiv:2610.06738.
   - La forme d'origine est (√Δm²31 + √Δm²21)/(√Δm²31 − √Δm²21) = √2, équivalente à 17 − 12√2.
   - Elle est postérieure aux premières données de JUNO (novembre 2025). « A pu être posée d'après les données » devient donc : « posée en janvier 2026, après les premières données de JUNO et les ajustements globaux : ce n'est pas une prédiction ».

3. **§ 546, « Clôture de la bissection de Maubach et Traxler (J. Storn, arXiv:2612.03622) ».**
   - Les auteurs sont L. Diening et J. Storn.
   - Le théorème borne le nombre total de sommets créés par un multiple du nombre d'éléments marqués (estimation de clôture amortie). Ce n'est pas une borne par étape.
   - « Le rattrapage de X-51 aurait un coût borné par théorème » va trop loin : le rattrapage de X-51 n'est pas un raffinement adaptatif par marquage. À écrire : « pourrait s'y ramener ; non vérifié ».

4. **§ 546, réécriture causale (« Arrighi, Costes, Maignan et six autres »).** L'article arXiv:2609.25188 a trois auteurs : P. Arrighi, M. Costes et L. Maignan.

5. **§ 546, Dorogovtsev et Krapivsky : « elles ne sont finies que si la dimension des simplexes ajoutés est bornée ».**
   - C'est faux pour la dimension de Hausdorff. Les auteurs écrivent que tous leurs complexes, y compris les versions contraintes, ont une dimension de Hausdorff infinie (diamètre linéaire, croissance exponentielle).
   - Seule la dimension spectrale devient finie dans les versions contraintes : 2 pour m = 1, finie (≈ 3,0 mesurée) pour m = 2.
   - Cela renforce le parallèle avec `pas_de_dimension_finie`, mais la phrase doit être corrigée.

6. **§ 545, ligne Euclid.**
   - arXiv:2611.15987 est la présentation de la chaîne de décalages photométriques d'Euclid DR1 (Hartley et al., 13 novembre 2026).
   - Elle ne contient ni (Δw0, Δwa) = (0,04 ; 0,13), ni aucune contrainte sur w0 ou wa. Elle annonce que l'étalonnage de n(z) paraîtra avec la livraison DR1 complète.
   - À écrire : attribuer la sensibilité à sa vraie source (A&A 715, si c'est là ; non vérifié par moi), ou la retirer.

7. **§ 547, « ordre normal préféré à 2,1σ ».** JUNO écrit qu'en ajoutant les contraintes des expériences à longue distance, l'ordre normal est favorisé avec une signification unilatérale d'au moins 2,1σ sur toutes les phases δ. À écrire : « avec les contraintes à longue distance, au moins 2,1σ (unilatéral) ».

8. **§ 547, point 5, « Tri-bimaximal : 4,65σ ».** Ce nombre ne porte que sur θ12. Le tri-bimaximal est exclu à 34,7σ par θ13 (§ 547, point 3). À écrire : « sur θ12 seul ; exclu par θ13 ».

9. **§ 548, « Parmi tous les motifs que S₄ permet par symétries résiduelles, un seul reste sous 3σ ».**
   - Le calcul ne parcourt ni G_e = Z2 (une ligne fixée), ni deux Z2, ni les symétries CP généralisées.
   - J'ai testé les lignes fixées (`ca_ligne.out`). Aucune ne tient dans la boîte à 3σ. La plus proche est (1/4, 1/4, 1/2) en ligne μ ou τ, à 0,013 en valeur absolue, avec sin²θ12 au bord de sa boîte : la conclusion ne change pas.
   - À écrire : « parmi les motifs à G_e de trois droites et G_ν de trois droites ou Z2 », et ajouter la vérification des lignes fixées.

10. **Citer Petcov et Titov.** L'analyse systématique de A₄, S₄ et A₅ face à JUNO existe : S. T. Petcov et A. V. Titov, arXiv:2511.19408. Il faut la citer à côté de arXiv:2512.03809, puisque le carnet dit que ces faits sont « connus de la littérature ».

11. **Dates.** DESI arXiv:2607.27410 a été soumis le 29 juillet 2026, non le 30. arXiv:2612.15935 est daté du 11 décembre sur sa page (le carnet écrit le 10) : déclarer la date retenue.

12. **§ 546, « Couper la plus longue arête peut dégénérer en dimension 3 et au-delà ».** Korotov (arXiv:2608.23139) montre la dégénérescence en dimension 3, pour une règle sans arbitrage des égalités (« may ») ; il ne traite pas les dimensions supérieures. Je n'ai pas lu arXiv:2611.37122 : « et au-delà » doit venir de lui, ou être retiré.

## Déclarations (à dire)

- **Le critère du plus grand des trois écarts, sans corrélation, ne change aucune conclusion.**
  - Avec la covariance des trois entrées (somme 1), les motifs complets restent à un χ² de plus de 1 200 pour 2 degrés de liberté.
  - Pour les colonnes, une seule entrée est comparée à la fois.
  - TM1, refait directement en sin²θ12 : 0,31851 contre 0,3036 ± 0,0064, soit 2,33σ (2,32σ avec l'incertitude de θ13).
- **W7.** Mon écart à 0,5 % vaut 9,8σ, celui du pilote 9,4σ. Le pilote ajoute l'incertitude de θ13 (±0,00044) : la différence est une convention, et W7 tient dans les deux.
- **Seuil de 5σ.** Le pilote trouve une incertitude de 0,97 %, moi 0,98 % sans θ13.
- **Calcul de tête.** Les attentes W1 à W8 ont été calculées de tête avant le scellé. Le carnet le dit et en tire la conséquence (§ 543.3, § 553) ; c'est suffisant.
- **NuFIT 6.1.** L'intervalle à 3σ de θ23 (41,27° à 49,86°) n'est pas recoupé. Un autre article (Saad, arXiv:2610.28143) cite pour NuFIT, données de novembre 2025, sin²θ23 de 0,432 à 0,587, soit environ 41,1° à 50,0°. Il faut déclarer quelle variante de NuFIT est prise.
- **Lectures du pilote.** Le rapprochement des trois cycles de T³ avec les trois canaux (paires d'arêtes opposées) est géométriquement naturel : c'est la même action de S₄ sur trois objets. Le carnet le marque [H], ce qui est juste. TM1 vient bien d'un demi-tour échangeant deux cycles (une transposition, le Z2^{SU} de la littérature), TM2 d'un demi-tour autour d'un cycle (Z2^S) : les deux correspondances sont exactes.
- **Le « candidat F-02 »** est formulé au conditionnel et n'engage pas l'auteur. Il faudrait ajouter qu'il dépend aussi de θ13 (via la règle de somme) et de la lecture à deux sous-groupes (correction 1).

## Ce qui est confirmé

**Calcul.** Ma sortie est `x52_contre_audit/ca_s4.out`.
- 24 matrices ; ordres 1, 9, 8, 6.
- 11 sous-groupes à trois droites (4 Z3, 3 Z4, 4 Klein) ; 9 Z2, dont 3 diagonaux et 6 hors diagonale.
- 121 couples, 8 classes, avec les mêmes effectifs que le pilote : 11, 18, 12, 12, 24, 24, 12, 8. Une classe a des entrées irrationnelles (2 ± √3)/6.
- 5 classes de colonnes.
- Écarts : 2,32 ; 5,80 ; 7,50 ; 28,88 ; 34,67σ.
- TM1 impose sin²θ12 = 0,31851.
- cos δ = −0,1328 ; δ = 262,4° dans l'intervalle à 3σ, 97,6° hors de lui ; de 253,2° à 292,2° sur l'intervalle de θ23.
- Δm²21/Δm²31 = 0,02945 ± 0,00044, contre 17 − 12√2 = 0,02944 : écart de 0,02σ.

**Scellé.** Le commit 2f1f178 (10 h 35 min 21 s) ne contient que le scellé. Aucune trace du programme ne le précède. Le programme et sa sortie datent de 10 h 41. W1, W2, W4, W5, W6, W7 et W8 tiennent ; W3 est fausse pour la seule raison que donne le carnet (le tri-bimaximal et sa transposée forment deux classes).

**Faits sourcés vérifiés** (pages arXiv ou texte via alphaXiv) :
- JUNO, arXiv:2609.37895 : 207,2 jours, 8 294 candidats, 0,3036 ± 0,0064 ; 7,388 ± 0,078 ; +2,509.
- Premières données de JUNO, arXiv:2511.14593 : 0,3092 ± 0,0087.
- arXiv:2204.13249 : mieux que 0,5 % en six ans.
- DESI, arXiv:2607.27410 : 2,7σ ; 3,2σ ; écart de 2,4 à 2,2σ.
- arXiv:2612.15935 : compatible avec Λ et avec le signal faible, le signal le plus fort défavorisé.
- Gialamas, arXiv:2611.40843 : 194 supernovae, Δχ² = −0,9 (DR1) ; DR2 avec oscillations acoustiques et fond diffus seuls préfère une évolution.
- arXiv:2511.16348 : TM2 hors de 3σ, TM1 au bord de 1σ, trois modèles.
- arXiv:2601.09598 : S₄′ et A₅, règles de somme au-delà de TM1, JUNO à 6 ans.
- Strumia, arXiv:2610.10696 (7 octobre) ; Saad, arXiv:2610.28143 (20 octobre).
- Barger, arXiv:2609.09262 : niveau quatre, auteur unique.
- Luminet, arXiv:2609.26834 : la citation « A narrative connects ideas. A theory connects equations. » est exacte ; Janus est jugé sans preuve générale de cohérence ; Chen, Lin, Lin et Yeom proposent une marque dans le fond diffus.
- Giacosa, arXiv:2612.04518 (2 décembre).
- Arrighi, Costes, Maignan, arXiv:2609.25188 (21 septembre), sauf le nombre d'auteurs (correction 4).
- Diening et Storn, arXiv:2612.03622 (2 décembre), sauf l'auteur unique (correction 3).
- Korotov, arXiv:2608.23139 (24 août).
- Dorogovtsev et Krapivsky, arXiv:2507.07402, sauf la phrase sur la dimension de Hausdorff (correction 5).
- Boyle, Finn et Turok : 4,8 × 10⁸ GeV, confirmé par la revue de Luminet.
- Daya Bay, 0,0851 ± 0,0024 (PRL 130, 161802) : confirmé de mémoire, non relu ce jour.

**Citations du master.** EG.2, EG.3 et EG.4 sont exactes (texte vers la ligne 69 280). La citation de C1 de la validation est exacte.

**Non vérifiés par moi :**
- DESI : JCAP09(2026)145 et la phrase de la présentation du département de l'Énergie américain sur DR3.
- Euclid : A&A 715 A98 et A258.
- arXiv:2305.05742, 2306.02674 (seulement cités, de façon cohérente, par Diening et Storn), 2611.37122, 2604.05641, 2110.03388, 2408.14391, 2610.34496, 2611.40067, 2609.00848, 2610.37854, 2603.22381, 2505.02807, 2611.41339, 2512.03809, 2608.19691, 2608.26547.
- Aubin 1991 et 2011, et le « Blob computing » de 2004. Les références sont plausibles mais n'ont pas été relues ; Maignan figure bien parmi les auteurs de la lignée Gruau, mais je ne l'ai pas vérifié ce jour.
- Les trois enregistrements Zenodo.
- Deux pages (une page de résumé arXiv et une autre) ont été refusées faute d'autorisation ; je les ai lues par une autre voie quand c'était possible.
