#!/bin/sh
# Contre-audit X-45, complements : (1) pouvoir de discrimination de la partie A : noyaux voisins (DEP ; DEC) = (1 ; 0,9) [lecture de X-44],
# (0,005 ; 0,9995) et (0,02 ; 0,998), meme protocole que la table (L = 4, paliers, telemetrie d'origine, quatre graines) ;
# (2) huit graines de plus a 27 M pas, lambda = 2 ; (3) deux chaines longues a L = 6, lambda = 2, demi-vie en pas.
# Champs : L mu lam mode pas rodage cadence graine tel ordre mu_ch pas_ch DEP DEC
EXE=${EXE:-./ca45_exe}
{
for g in 8611 8612; do echo "6 3 2 1 200000000 40000000 50000 $g 0 0 0 0"; done
for v in "1 0.9" "0.005 0.9995" "0.02 0.998"; do for g in 7201 7202 7203 7204; do
  for lam in 0.5 1 2; do echo "4 3 $lam 0 6000000 1500000 400 $g 1 0 0 0 $v"; done
  echo "4 3 2 0 12000000 3000000 400 $g 1 0 0 0 $v"; done; done
for g in 7109 7110 7111 7112 7113 7114 7115 7116; do echo "4 3 2 0 27000000 6750000 400 $g 1 0"; done
} | xargs -P 2 -L 1 sh -c "$EXE \$0 \$@"
