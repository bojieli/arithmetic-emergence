import json,math
from collections import Counter
from pathlib import Path
growth=Path('../../round207/growth')
def read(name):return json.loads((growth/(name+'.json')).read_text())
heat={(u['L'],u['wrap']):math.log2(v[3]/v[4]) for u,v in zip(read('key'),read('weighted')) if u['d']==3 and v}
key=[tuple(map(float,line.split())) for line in open('key.txt')]
p=json.load(open('estimates.json'))
rows=sorted(zip(key,p))
def summarize(group,label):
 def stat(mode):
  outcomes=Counter('ok' if s[mode]==k[1] else 'none' if s[mode] is None else 'bad' for k,s in group)
  return ' '.join(str(outcomes[o]) for o in ['ok','bad','none'])
 print(label,stat('nominal'),stat('decision'),sum(s['stable'] for k,s in group))
print('group nominal(correct wrong abstain) spectral(correct wrong abstain) certified-decisions')
linear=[r for r in rows if r[0][-1]==0]
summarize(linear,'linear')
for j,name in enumerate(['L','d','wrap','counter']):
 for v in sorted({x[0][j] for x in linear}):
  summarize([r for r in linear if r[0][j]==v],name+'='+str(int(v)))
summarize([r for r in rows if r[0][-1]],'nonlinear')
print('max absolute difference vs R207 weighted, d=3, point, 64→256',max(abs(s['slopes'][-1]-heat[k[0],k[2]]) for k,s in linear if k[1]==3 and k[3]==-1))
print('L d wrap counter amplitude degree-estimate decision stable slopes[t=1,2,4,16,64] R207-weighted-last')
for k,s in rows:
 print(*map(int,k[:4]),k[4],round(s['degree'],7),s['decision'] or '-',int(s['stable']),*[round(x,6) if x else None for x in s['slopes']],round(heat[k[0],k[2]],7) if k[1]==3 and k[3]==-1 else '-')
