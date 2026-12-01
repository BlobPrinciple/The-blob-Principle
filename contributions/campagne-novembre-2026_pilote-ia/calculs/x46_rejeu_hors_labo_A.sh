#!/bin/sh
# Rejeu hors laboratoire des commandes de la séance de septembre 2026 (programmes de l'auteur reconstruits, non versés).
echo "# R2 — n_c, 2 000 000 de pas, graines 1 2 3 (sortie : L mu graine n_c puis rapports des classes 4 à 9)"
for L in 4 5 6; do for m in 1.0 2.0; do for s in 1 2 3; do ./cyc2 $L 2000000 $s $m; done; done; done
echo "# R4 — clic, L = 4, 3 000 000 de pas, graine 1"
for m in 3.0 2.0 1.0; do ./clic 4 3000000 1 $m; echo; done
echo "# hors scellé — cycle, L = 5, 4 000 000 de pas, graine 1 (la séance en cite les rapports)"
for m in 3.0 2.0 1.0; do ./cyc 5 4000000 1 $m; echo; done
