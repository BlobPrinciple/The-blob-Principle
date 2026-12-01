"""Contre-audit X-41 : n_c (zero du bilan) contre le sommet du flux des +1 (sommet parabolique sur trois classes),
et zero de la difference arriere c(n) - c(n-1) ; verification de l'identite E2 sur la fenetre (c(n) - d(n+1))."""
import json, sys
for f in sys.argv[1:]:
    for l in open(f):
        r = json.loads(l)
        c = {int(k): v for k, v in r['plus_un'].items()}; d = {int(k): v for k, v in r['moins_un'].items()}
        m = max(c, key=c.get)
        y0, y1, y2 = c.get(m-1, 0), c[m], c.get(m+1, 0)
        som = m + 0.5*(y0-y2)/(y0-2*y1+y2)
        diff = None
        for n in sorted(c):
            if n-1 in c and n+1 in c and c[n]-c[n-1] > 0 >= c[n+1]-c[n]:
                a0 = c[n]-c[n-1]; a1 = c[n+1]-c[n]; diff = n + a0/(a0-a1); break
        ecart = max(abs(c[n]-d.get(n+1, 0)) for n in c if c[n] >= 10000)
        print(json.dumps(dict(action=(r['alpha'], r['b']), L=r['L'], mu=r['mu'], q=round(r['q'], 3), graine=r['graine'], n_c=r['n_c'],
              sommet_parabolique_du_flux=round(som, 3), zero_de_c_n_moins_c_n_moins_1=round(diff, 3) if diff else None,
              n_c_moins_sommet=round(r['n_c']-som, 3), plus_grand_ecart_E2=ecart, N1_final=r['N1_final'])))
