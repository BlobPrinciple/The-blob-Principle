#!/bin/sh
# Contre-audit X-44 : tours du noyau recode. Graines 9101 a 9404 (distinctes de celles du pilote).
# Champs : L mu lam mode redis pas rodage cadence graine [s32]
EXE=${EXE:-./ca_bain_exe}   # compiler d abord : gcc -O2 -o ca_bain_exe ca_bain.c -lm
{
for g in 9101 9102 9103 9104; do echo "4 3 1 0 1 27000000 3000000 10037 $g"; done          # (a) P1 lam=1, paliers, reparti
for g in 9201 9202 9203 9204; do echo "5 3 1 1 1 99000000 11000000 10000 $g"; done         # (b) P3-L5, continu par pas
for g in 9301 9302 9303 9304; do echo "5 3 1 2 1 162000000 18000000 10000 $g"; done        # (c) P4-L5, par balayage
for g in 9111 9112; do echo "4 3 0.5 0 1 27000000 3000000 10037 $g"; echo "4 3 2 0 1 27000000 3000000 10037 $g"; done   # P1 autres lambda
for g in 9121 9122; do echo "4 3 0 1 1 100000000 10000000 10000 $g"; done                  # temoin sans bain
for g in 9131 9132; do echo "4 3 1 0 0 27000000 3000000 10037 $g"; done                    # bras temoin (bain detruit)
for g in 9401 9402; do echo "6 3 1 1 1 216000000 24000000 20000 $g"; echo "6 3 1 2 1 549000000 61000000 50000 $g"; done  # P3-L6, P4-L6
} | xargs -P 2 -L 1 sh -c "$EXE \$0 \$@"
