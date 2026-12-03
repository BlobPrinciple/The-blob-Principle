import sys, importlib.util, pathlib
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('m', pathlib.Path(__file__).resolve().parent / 'ca_capture.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
cs, r, L = m.run(52, 12, 'a', fin=21)
print("capture de 12 battements (10 à 21), fil n° 52, une passe par battement")
for t, N, q, d, a, vol, val, n, v in L:
    print(f"  {t:2d} {N:8d} {q:.3f} dette {d:8d} attente {a:6d} vol {vol:8.2f} valence {val}")
