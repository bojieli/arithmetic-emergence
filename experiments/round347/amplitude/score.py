from pathlib import Path
import json
G=json.loads(Path('series.json').read_text());D=json.loads(Path('weights.json').read_text());J=json.loads(Path('refine.json').read_text())
H=json.loads(Path('direct.json').read_text());Q=json.loads(Path('final.json').read_text())
assert len(G)==len(D)==504
assert all(abs(G[k]['lower']-v)<2.e-10 for k,v in H.items())
for k,v in J['series'].items():
 if v['lower']>G[k]['lower']:G[k]=v;D[k]=J['weights'][k]
assert all(abs(G[k]['lower']-v)<2.e-10 for k,v in Q.items())
for key,g in G.items():
 assert abs(g['lower']-g['raw']+2*g['tail'])<1e-12
 assert sum(map(abs,D[key]['w'].values()))<=1+1e-12
for rev in '012':
 m,k=min((v['lower'],s) for s,v in G.items() if s[0]==rev)
 print('ordering',rev,'lower',m,k,'alias penalty',2*G[k]['tail'],'direct check',Q[k])
