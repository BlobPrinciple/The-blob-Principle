#!/bin/sh
# X-47, contre-audit, troisième passage. EXE : x47_poche.c compilé hors dépôt ; EXE1 : x47_upt.c ; RELEVES : dossier des relevés du pilote.
$EXE 4 3 300000 4848 0.4 0.05 2 0.01 0.999 0 0 0 10000 1000000 693 500 tr_loc.txt 7 ca_loc.bin 1 > ca_loc.json      # tour court, bras local, trace
$EXE1 4 3 300000 4848 0.4 0.05 2 0.01 0.999 0 0 0 10000 1000000 693 500 - 7 > ca_loc_upt.json                        # même tour, premier programme
python3 ca3_controle.py tr_loc.txt ca_loc.bin
$EXE 4 3 40000000 48101 0.4 0.05 2 0.01 0.999 0 0 0 10000 1000000 693 500 - 7 rejeu.bin 1 > rejeu.json             # chaîne de production rejouée
cmp rejeu.bin $RELEVES/poche_L4_local_48101.bin
python3 ca3_poche.py $RELEVES > ca3_poche.out
