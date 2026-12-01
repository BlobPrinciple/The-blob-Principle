#!/usr/bin/env python3
"""X-43, erratum de X-41 et X-42 : chaque citation du master V346 est-elle une sous-chaîne exacte du texte ?

Le master est un fichier de l'auteur ; il n'est pas versé. Les blancs (espaces, sauts de ligne de la mise
en page) sont ramenés à une espace avant la comparaison ; rien d'autre n'est normalisé (apostrophes
typographiques comprises).

Usage : python3 x43_citations_du_master.py <master V346 en texte>
"""
import re, sys
src = open(sys.argv[1], encoding='utf-8', errors='replace').read()
norm = re.sub(r'\s+', ' ', src)
Q = [
 "le point de production historique (μ, α, b) = (3 ; 0,4 ; 0,05) n’est pas dans la région intéressante",
 "resserré, non retiré",
 "Chercher l’attracteur critique dans le régime entraîné plutôt que par balayage de couplages.",
 "Si la criticité du Blob est celle d’un système entraîné, elle n’est atteignable par aucun réglage : c’est un attracteur dynamique.",
 "Tout système a un temps propre.",
 "Le bruit de sous-convergence n’est pas neutre : il imite systématiquement le signal recherché.",
 "la valeur à L = 6 passe de 6,00930 ± 0,021 (3 graines, 2 M) à 5,93444 (1 graine, 20 M)",
 "⟨n_e⟩ traversant d★ = 5,1043 entre 2,3 et 2,4",
 "Première susceptibilité croissante du corpus.",
 "la transition est lisse",
 "2,40087 · 2,38055 · 2,40407",
 "payer assez de temps propre et reproduire avec un second moteur",
 "Pas de « run until pass ».",
 "Qualifier le régime du bain",
 "Le bain transforme, il ne détruit pas.",
 "La balance détaillée est volontairement abandonnée : le système a une mémoire.",
 "C2-R n’est pas franchi, aucun point fixe RG, ξ borné.",
 "condensation (gini 0,17, plus uniforme qu’à μ = 3)",
 "BATH-NESS-NUM : FAIL",
 "doit être refait à durée contrôlée",
 "Règle permanente : le budget de mesure se gèle avant de lire",
 "Le critère d’arrêt était le résultat.",
 "L5 PASS, réplication FAIL",
 "bande μ ∈ [2,0 ; 2,3]",
 "97,7 à L = 5",
 "1,09 M propositions",
 "n̄_e = 6x/(1+x) est déterministe en x",
 "L4/L5 PASS, réplication FAIL",
 "⟨N₃⟩ = 269,63",
 "tient · loi d’échelle à refaire",
 "gel par calcification",
 "le prétendu premier ordre à μ = 2 (maillage trop grossier ; la transition est lisse)",
 "4 chaînes × 45 000 mesures = 360 M propositions",
 "108 M suffisants pour 397 temps propres",
 "L^{5,943}",
 "Le verrou C2 n’est plus « trouver le mode lent ».",
 "Un champ B_e par arête.",
 "premier mécanisme cosmogonique reproduit",
 "χ ∼ N₀^{1,88}",
 "27,3 à L = 4",
 "L7 tenu à l’écart",
]
bad = 0
for q in Q:
    ok = q in norm
    bad += (not ok)
    print(('OK   ' if ok else 'ABSENT'), q[:110])
print('absentes :', bad, 'sur', len(Q))
