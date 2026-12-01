#!/bin/sh
# X-47, contre-audit, second passage. EXE4 et EXE1 : x47_pr4.c et x47_upt.c compilés hors dépôt (gcc -O2 ... -lm).
$EXE4 4 3 10000000 47401 0.4 0.05 2 0.01 0.999 0 0 0 10000 1000000 693 500 - 7 11 > r4_local.json   # chaîne locale 47401 de x47_pr4.out
$EXE1 4 3 10000000 47401 0.4 0.05 2 0.01 0.999 0 0 0 10000 1000000 693 500 - 7    > r1_local.json   # même tour, premier programme
$EXE4 4 3 10000000 47402 0.4 0.05 2 0.01 0.999 1 0 0 10000 1000000 693 500 - 7 11 > r4_mel.json     # chaîne mélangée 47402
$EXE4 4 3 2000000 61 0.4 0.05 2 0.01 0.999 1 0 0 10000 1000000 693 500 - 7 11    > r61.json        # essai de la graine 61 cité par le scellé 668c302
