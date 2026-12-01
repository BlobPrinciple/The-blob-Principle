#!/bin/sh
# X-47, contre-audit : essais courts (L = 4, graine 4747). EXE1 et EXE2 : x47_upt.c et x47_upt2.c compilés hors dépôt (gcc -O2 ... -lm).
# 1. Second générateur : avec lambda = 0, le bras mélangé doit refaire exactement le tour sans bain (même suite de tirages, bain total conservé).
# 2. Second instrument : x47_upt2.c avec fenêtres (seuil 11) doit rendre les champs de x47_upt.c à l'identique.
# 3. Tour du contre-auditeur : 40 000 000 de pas, trois bras, germe, trace (lue par ca_tour.py).
$EXE1 4 3 10000000 4747 0.4 0.05 0 0.01 0.999 0 1000000 14747 > g_m0.json
$EXE1 4 3 10000000 4747 0.4 0.05 0 0.01 0.999 1 1000000 14747 > g_m1.json
$EXE1 4 3 10000000 4747 0.4 0.05 2 0.01 0.999 1 1000000 14747 > g_p1.json
$EXE2 4 3 10000000 4747 0.4 0.05 2 0.01 0.999 1 1000000 14747 10000 1000000 693 500 - 7 11 > g_p2.json
for a in "local 2 0" "melange 2 1" "sans_bain 0 0"; do set -- $a
  $EXE1 4 3 40000000 4747 0.4 0.05 $2 0.01 0.999 $3 0 0 10000 1000000 693 500 trace_$1.txt 7 > tour_$1.json; done
