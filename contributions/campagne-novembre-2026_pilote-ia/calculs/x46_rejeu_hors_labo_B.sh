#!/bin/sh
echo "# R1 — calcification, L = 5, 4 000 000 de pas, graine 1"
for m in 3.0 1.0; do ./calc 5 4000000 1 $m; echo; done
echo "# R3 — audit de durée, graine 1, mu = 1"
for n in 8000000 24000000; do ./cyc2 4 $n 1 1.0; done
for n in 8000000 20000000; do ./cyc2 6 $n 1 1.0; done
