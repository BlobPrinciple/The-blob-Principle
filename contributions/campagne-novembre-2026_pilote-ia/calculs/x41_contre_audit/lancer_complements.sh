#!/bin/bash
# Complements : (1) n_c selon le tirage (q = 1/3, 1/2, 2/3), huit graines, L = 4, mu = 1, A0 et A1 ;
# (2) separation des termes alpha et b, mu = 1, L = 4 (3.10^6) et L = 5 (6.10^6), q = 1/2.
cd "$(dirname "$0")"
gcc -O2 -o moteur_independant moteur_independant.c -lm || exit 1
{
for q in 0.3333333333 0.5 0.6666666667; do for g in 301 302 303 304 305 306 307 308; do
  echo "4 1 3000000 $g 0 0 $q"; echo "4 1 3000000 $g 0.4 0.05 $q"; done; done
for g in 401 402 403; do
  echo "4 1 3000000 $g 0.4 0 0.5"; echo "4 1 3000000 $g 0 0.05 0.5"
  echo "5 1 6000000 $g 0.4 0 0.5"; echo "5 1 6000000 $g 0 0.05 0.5"
done
} | xargs -P 2 -L 1 sh -c './moteur_independant $0 $1 $2 $3 $4 $5 $6' > complements.out
