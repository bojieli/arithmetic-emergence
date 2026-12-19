from collections import Counter,defaultdict
from math import gcd
from pathlib import Path
import json
def count(p):
 data={k:defaultdict(Counter) for k in ['phase','known_a','pair','both_pairs','reference']}
 for a in range(p):
  for b in range(p):
   u=a*b%p
   for j in range(p):
    x=(u+j)%p;y=(x+b)%p;z=(x+a)%p
    for name,key in [('phase',x),('known_a',(a,x)),('pair',(x,y)),('both_pairs',(x,y,z)),('reference',(x,j))]:
     data[name][key][u]+=1
 def optimal(classes):return sum(max(freq.values()) for freq in classes.values())
 scores={k:optimal(d) for k,d in data.items()}
 assert scores['reference']==scores['both_pairs']==p**3
 assert scores['known_a']==scores['pair']==p*sum(gcd(p,a) for a in range(p))
 for (a,x),freq in data['known_a'].items():
  assert len(freq)==p//gcd(a,p) and len(set(freq.values()))==1
 return dict(p=p,correct=scores,total=p**3,unit=1/p)
result=[count(p) for p in range(2,22)]
Path('results.json').write_text(json.dumps(result,indent=1))
for row in result:
 if row['p'] in [5,7,12]:print(row)
