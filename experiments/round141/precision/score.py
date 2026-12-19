from collections import Counter
import json
rows=json.load(open('data.json'))
for threshold in [1e-12,1e-10]:
 for ix,p in enumerate([28,32,36,40,44,48,0]):
  counts=Counter();when=[]
  for j,r in rows:
   _,q,a,b,_,_,g,*_=j
   def read(x):
    m=6+6*ix
    v=x[m:m+6]
    return int(v[1]) if min(v[::2])>threshold and len(set(v[1::2]))==1 else 5
   c=list(map(read,r))
   n,y=next(((i,h)for i,h in enumerate(c)if i>=2 and h!=5 and h==c[i-1]==c[i-2]),(-1,5))
   if not g or min(a,b)<0:
    counts['false' if any(h!=5 for h in c)else 'quiet']+=1
    counts['false_triple']+=y!=5
   else:
    counts['hit'if y==a*b%5 else 'blank'if y==5 else 'wrong']+=1
    counts['any_wrong']+=any(h!=5 and h!=a*b%5 for h in c)
    counts['enclosed_hit']+=y==a*b%5 and min(r[n][4:6])>=.5
    when.append(n/10 if n>=0 else None)
  print(threshold,p,dict(counts),when)
