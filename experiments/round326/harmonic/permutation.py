from exact import *
from collections import Counter
out={}
for tag in tags:
 row=modes(tag);pairs={}
 for i,j in itertools.combinations(range(3),2):
  for k,l in itertools.permutations(range(3),2):
   pairs[f'{i}{j}/{k}{l}']=next((e for e in range(32) if conv(row[i],orig[l],e)!=conv(row[j],orig[k],e)),None)
 out[tag]=pairs
print(Counter(v for p in out.values() for v in p.values()))
print([(tag,k) for tag,p in out.items() for k,v in p.items() if v is None])
Path('permutation.json').write_text(json.dumps(out))
