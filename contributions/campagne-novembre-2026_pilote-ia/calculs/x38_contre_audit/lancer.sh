#!/bin/sh
# Contre-audit X-38 : relance les calculs. Usage : sh lancer.sh   (depuis n'importe ou)
cd "$(dirname "$0")" || exit 1
run() { o=$1; shift; python3 -I ca_x38.py "$@" > "$o" 2>&1; echo "$o : code $?"; }
run P1.out P1
run P2.out P2
run p19.out p19
run P5.out P5
run poly.out poly
run P3a_100_g10.out P3a 100 10 1
run P3a_20_g12.out P3a 20 12 1000
run P3a_g4_sequentiel_4000.out P3a 4000 4 1 sequentiel
run P3a_sequentiel_200_g6.out P3a 200 6 7000 sequentiel
run P3a_adverse_30_g10.out P3a 30 10 500 appariement adverse
run P3b_50_g10.out P3b 50 10 1
run P4_30_g11.out P4 30 11 1
run P7P9.out P7P9
run P8P10_6.out P8P10 6
run P8m_2000.out P8m 2000 3
run P12P13_7.out P12P13 7
run P6_60.out P6 60 6 38
run P11_9.out P11 9
run lemmeA.out lemmeA 3000 150 5
run obs.out obs 11 9 400 6
run compte_151.out compte 151
run compte_301.out compte 301
