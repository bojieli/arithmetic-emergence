import json
from pathlib import Path
def get(key):return json.loads(Path(key+'.json').read_text())
D=get('gram');G=get('audit');B=get('bump');C=get('continuous');T=get('double')
assert len(D)==336 and len(B)==56 and len(T)==len(C)==6
for key,v in D.items():assert abs(sum(map(abs,v['w'].copy()))-1)<1e-10
for s in '01':
 print('common' if s=='1' else 'independent',min((q,k) for k,q in G['grad'].items() if k.startswith(s)))
print('radius change',max(abs(G['grad'][k]-v['radius']) for k,v in D.items()),'cosine error',max(G['cos'].values()))
for k,v in T.items():
 observed=B[k]['fine']
 assert observed<=v['upper']+1.e-12 and observed<=C[k]['upper']+1.e-12
 assert abs(observed-v['grid'])<1.e-10
 print(k,B[k]['norm'],observed,v['grid'],v['upper'])
print('max spectral-grid disagreement',max(abs(B[k]['fine']-v['grid']) for k,v in T.items()))
print('coarse and fine near ambiguity',sum(q['coarse']<=2e-6 for q in B.values()),sum(q['fine']<=2e-6 for q in B.values()))
