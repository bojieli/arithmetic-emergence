from pathlib import Path
import json
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 24 batches')
for f in files:
 ref=Path('../../round1682/turn/results/1681')/f.parent.name/f.name
 if not ref.exists():print('awaiting',ref);continue
 def load(p):return {(x['site'],x['arm']):x for x in json.loads(p.read_text()) if x['center']==28}
 pos,neg=load(ref),load(f)
 assert len(pos)==len(neg)==10
 results=[]
 for key,b in sorted(neg.items()):
  site,i=key
  a=pos[key];p,q=a['obs'],b['obs']
  if i==0:assert p==q and abs(a['initial']-b['initial'])<1e-8
  ok=(p==q==None) if i<2 else (p!=None and q!=None and (i==4 or q<p))
  results.append(a['physical'] and b['physical'] and ok)
  print(site,i,ok,a['scalar'],b['scalar'],p,q,a['pred'],b['pred'],b['startY'],b['launch']-a['launch'])
 print(f.stem,all(results))
