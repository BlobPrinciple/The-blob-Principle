#!/bin/sh
# Contre-audit X-45, partie A : L = 4, mu = 3, paliers (mode 0), rodage = premier quart, cadence 400.
# Graines 7101 a 7108 (huit, distinctes de celles du pilote). Champs : L mu lam mode pas rodage cadence graine tel [ordre]
# Compiler d abord : gcc -O2 -o ca45_exe ca45_bain.c -lm ; puis EXE=./ca45_exe sh lance_A.sh > A.out ; effacer ca45_exe ensuite
EXE=${EXE:-./ca45_exe}
{
for tel in 1 0; do
  for g in 7101 7102 7103 7104 7105 7106 7107 7108; do
    for lam in 0 0.5 1 2; do echo "4 3 $lam 0 6000000 1500000 400 $g $tel 0"; done
    for M in 3 9 12 27; do P=$((M*1000000)); echo "4 3 2 0 $P $((P/4)) 400 $g $tel 0"; done
  done
done
for g in 7101 7102 7103 7104; do echo "4 3 2 0 12000000 3000000 400 $g 1 1"; done   # ordre de x45_bain.c (decroissance apres le mouvement)
} | xargs -P 2 -L 1 sh -c "$EXE \$0 \$@"
