#!/bin/sh
# Hypothese d'essai (non scellee, lue apres coup) : signe du biais 3->2 retourne (s32 = +1), L = 4, paliers, bain reparti.
EXE=${EXE:-./ca_bain_exe}   # compiler d abord : gcc -O2 -o ca_bain_exe ca_bain.c -lm
for lam in 0.5 1 2; do echo "4 3 $lam 0 1 13500000 1500000 10037 95$(echo $lam | tr -d .) 1"; done | xargs -P 2 -L 1 sh -c "$EXE \$0 \$@"
