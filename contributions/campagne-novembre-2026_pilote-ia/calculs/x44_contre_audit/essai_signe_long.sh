#!/bin/sh
# Hypothese d'essai, lue apres coup, NON scellee : s32 = +1. Quatre graines par lambda a L = 4 (paliers), puis la taille (un depart par configuration).
EXE=${EXE:-./ca_bain_exe}   # compiler d abord : gcc -O2 -o ca_bain_exe ca_bain.c -lm
{
for lam in 0.5 1 2; do for g in 1 2 3 4; do echo "4 3 $lam 0 1 27000000 3000000 10037 96$g$(echo $lam | tr -d .) 1"; done; done
echo "4 3 1 1 1 27000000 3000000 10000 9701 1"
echo "5 3 1 1 1 99000000 11000000 10000 9702 1"
echo "5 3 1 2 1 162000000 18000000 10000 9703 1"
echo "6 3 1 1 1 216000000 24000000 20000 9704 1"
echo "6 3 1 2 1 549000000 61000000 50000 9705 1"
} | xargs -P 2 -L 1 sh -c "$EXE \$0 \$@"
