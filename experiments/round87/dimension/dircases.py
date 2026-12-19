from holdout import collection
from pathlib import Path
import json
def graph():
 cases={k:v for k,v in collection().items() if v['mode'] in [0,2]}
 for k,v in collection().items():
  if v['mode']==0 and v['d']==2:cases['mix'+k]=dict(v,mode=4)
 cases['radial']=dict(d=2,mode=3,weights=[1.5]*2)
 return cases
if __name__=='__main__':
 lines=[str(json.loads(Path('mixed.json').read_text())['ratio']),next(l for l in Path('wide.txt').read_text().splitlines() if l.startswith('coefficient'))[12:]]
 lines+=[' '.join(map(str,[k,v['d'],v['mode'],*v['weights']])) for k,v in graph().items()]
 Path('dir-requests.txt').write_text('\n'.join(lines)+'\n')
