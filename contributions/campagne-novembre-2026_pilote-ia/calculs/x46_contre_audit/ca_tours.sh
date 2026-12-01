#!/bin/sh
# X-46, contre-audit indépendant : tours lancés par le contre-auditeur (graines à lui, jamais celles du pilote ni de la séance).
# Usage : sh ca_tours.sh CHEMIN_CYC2 CHEMIN_X46 BLOC
#   CHEMIN_CYC2 : binaire compilé (hors laboratoire, non versé) du coureur de l'auteur reconstruit (g++ -O3 -march=native cyc2.cpp)
#   CHEMIN_X46  : binaire du programme du pilote (gcc -O2 x46_coureur.c -lm)
#   BLOC : s3   -> cyc2, 24 graines (101 à 124), 2 000 000 de pas, (L = 4, mu = 1) et (L = 6, mu = 1)
#          d4   -> cyc2, (L = 4, mu = 1), 24 000 000 de pas, graines 101 à 104 ; pilote, (L = 4, mu = 1), 2 000 000 de pas graines 9001 à 9024, 24 000 000 de pas graines 9001 à 9006
#          d6   -> pilote, (L = 6, mu = 1), 2 000 000 de pas graines 9001 à 9012, 20 000 000 de pas graines 9001 à 9006
# Sorties : lignes « cyc2 L mu graine n_c r4..r9 » (format de l'auteur, préfixé) et lignes JSON du pilote préfixées « x46 ».
C=$1; X=$2
case "$3" in
 s3) for L in 4 6; do for s in $(seq 101 124); do printf "cyc2 2000000 "; "$C" $L 2000000 $s 1.0; done; done ;;
 d4) for s in 101 102 103 104; do printf "cyc2 24000000 "; "$C" 4 24000000 $s 1.0; done
     for s in $(seq 9001 9024); do printf "x46 "; "$X" 4 1 2000000 $s; done
     for s in $(seq 9001 9006); do printf "x46 "; "$X" 4 1 24000000 $s; done ;;
 d6) for s in $(seq 9001 9012); do printf "x46 "; "$X" 6 1 2000000 $s; done
     for s in $(seq 9001 9006); do printf "x46 "; "$X" 6 1 20000000 $s; done ;;
esac
# bloc ajouté en cours de contre-audit (avant lecture de ses résultats) : deux cellules de plus pour S3, cyc2, graines 101 à 124, 2 000 000 de pas
case "$3" in
 s3b) for c in "4 2.0" "5 1.0"; do set -- $c; for s in $(seq 101 124); do printf "cyc2 2000000 "; "$C" $1 2000000 $s $2; done; done ;;
esac
# bloc ajouté après lecture de ca_mesures.out (écart de 1,9 sigma à (L = 4, mu = 2)) : 24 graines de plus dans chaque programme, (L = 4, mu = 2), 2 000 000 de pas.
# Règle fixée avant de lancer : si sur 48 + 48 graines l'écart est sous 2 sigma, il est tenu pour du hasard.
case "$3" in
 s3c) for s in $(seq 125 148); do printf "cyc2 2000000 "; "$C" 4 2000000 $s 2.0; done
      for s in $(seq 9101 9124); do printf "x46 "; "$X" 4 2 2000000 $s; done ;;
esac
