#!/bin/bash
# Contre-audit X-41 : les tours du moteur independant. Graines 101-103 (q = 1/3) et 201-203 (q = 1/2).
cd "$(dirname "$0")"
gcc -O2 -o moteur_independant moteur_independant.c -lm || exit 1
{
for q in 0.3333333333 0.5; do
  if [ $q = 0.5 ]; then G="201 202 203"; else G="101 102 103"; fi
  for g in $G; do
    for mu in 1 2 3; do echo "4 $mu 3000000 $g 0.4 0.05 $q 500000"; done
    echo "4 1 3000000 $g 0 0 $q 500000"
    echo "5 1 6000000 $g 0 0 $q 0"
    echo "5 1 6000000 $g 0.4 0.05 $q 0"
    echo "5 2 6000000 $g 0.4 0.05 $q 0"
    echo "5 3 6000000 $g 0.4 0.05 $q 0"
  done
done
} | xargs -P 2 -L 1 sh -c './moteur_independant $0 $1 $2 $3 $4 $5 $6 $7' > tours.out
