#!/bin/sh
# Contre-audit X-45, partie B : mu = 3, decroissance continue, telemetrie corrigee (tel = 0), ordre de la convention 2.
# Trois departs froids et un depart chaud (2 000 000 x N0/64 pas a mu = 1 sans bain) par configuration ; rodage = premier cinquieme.
# Champs : L mu lam mode pas rodage cadence graine tel ordre [mu_ch pas_ch]
EXE=${EXE:-./ca45_exe}
c(){ L=$1; lam=$2; mode=$3; P=$4; g0=$5; R=$((P/5)); C=$((P/4000)); W=$((2000000*L*L*L/64))
  for i in 1 2 3; do echo "$L 3 $lam $mode $P $R $C $((g0+i)) 0 0"; done; echo "$L 3 $lam $mode $P $R $C $((g0+4)) 0 0 1 $W"; }
{
c 6 2 1 100000000 8600; c 6 0.5 2 120000000 8620
c 5 2 1 60000000 8500;  c 5 0.5 2 50000000 8520
c 4 2 1 15000000 8400;  c 4 0.5 2 15000000 8420
for g in 8641 8642; do echo "6 3 2 2 180000000 36000000 45000 $g 0 0"; done
for g in 8541 8542; do echo "5 3 2 2 70000000 14000000 17500 $g 0 0"; done
for g in 8651 8652; do echo "6 3 0 1 50000000 10000000 12500 $g 0 0"; done
} | xargs -P 2 -L 1 sh -c "$EXE \$0 \$@"
