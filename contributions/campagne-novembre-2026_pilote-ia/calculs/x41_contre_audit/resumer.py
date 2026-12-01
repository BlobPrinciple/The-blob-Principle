"""Contre-audit X-41 : resume des tours du moteur independant (tours.out)."""
import json, statistics as st, sys
R=[json.loads(l) for l in open(sys.argv[1] if len(sys.argv)>1 else 'tours.out')]
G={}
for r in R: G.setdefault((r['alpha'],r['b'],r['L'],r['mu'],r['pas'],round(r['q'],3)),[]).append(r)
def ms(v): return (st.mean(v), st.stdev(v)/len(v)**0.5 if len(v)>1 else 0)
print("variete fermee partout :", all(r['variete_fermee_finale'] and r['controles_echoues']==0 for r in R), "controles intermediaires :", sum(r['controles_intermediaires'] for r in R))
for k in sorted(G):
    v=G[k]
    f=lambda key: ms([r[key] for r in v])
    stat=[round(r['N3_quarts'][3]/r['N3_quarts'][2]-1,3) for r in v]
    print(dict(action=(k[0],k[1]),L=k[2],mu=k[3],pas=k[4],q=k[5],graines=len(v),
      N3=tuple(round(x,1) for x in f('N3_moyen')), N1_sur_N0=tuple(round(x,3) for x in f('aretes_par_sommet')),
      valence=tuple(round(x,4) for x in f('valence_moyenne')), rho=round(f('rho')[0],3), n_c=tuple(round(x,3) for x in f('n_c')), n_c_graines=[r['n_c'] for r in v],
      acceptes=[r['acceptes'] for r in v], ouverts=[r['ouverts'] for r in v], part_fermes=[r['part_fermes'] for r in v], delai=[r['delai_median'] for r in v],
      ouverts_sur_N3final=[round(r['ouverts']/r['N3_final'],3) for r in v], derive_quarts=stat))
