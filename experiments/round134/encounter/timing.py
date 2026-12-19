from run import *
from collections import Counter
for D in [5.5,7,9]:
 ds=[(j[2:4],r)for j,r in json.load(open('arrival.json'))if j[-1]==D]
 for k in (1,3):
  count=Counter();ts=[]
  for (a,b),r in ds:
   t,v=next(((r[i][0],r[i][1])for i in range(k-1,len(r))if r[i][1]!=None and all(r[i-j][1]==r[i][1]for j in range(k))),(None,None))
   if min(a,b)<0:count['false'if v!=None else 'silent']+=1
   else:
    count['blank'if v==None else 'correct' if v==a*b%5 else 'wrong']+=1
    if t!=None:ts.append(t)
  print(D,k,count,min(ts,default=None),max(ts,default=None))
