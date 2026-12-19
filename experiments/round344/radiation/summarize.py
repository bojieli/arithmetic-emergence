from statistics import median
from math import isfinite
def data(name,size):
 a=[list(map(float,s.split()))for s in open(name+'.txt')]
 assert len(a)==size and all(isfinite(v)for r in a for v in r)
 return a
a=data('combined',480);b=data('gradient',640);raw=data('beat',640)
for v in (0,1):
 for n in (4,8,16,32):
  rows=[x for x in a if x[1]==n and x[2]==v]
  assert len(rows)==60 and min(r[4]for r in rows)>.001
  y=[median(x[i]for x in rows)for i in (5,6,9)]
  print('collision',v,n,*y,max(x[6]for x in rows),max(x[9]for x in rows))
  if n==32 and v:assert min(z/w for z,w in zip(prev,y))>30
  prev=y
for m in range(4):
 for n in (4,8,16,32,64):
  rows=[(x,y)for x,y in zip(raw,b)if x[1]==m and x[2]==n]
  assert len(rows)==32 and all(x[:3]==y[:3]for x,y in rows)
  values=[median(z for z in col)for col in zip(*[(x[7],y[3],y[4])for x,y in rows])]
  print('beat',m,n,*values)
  if n==64 and m==3:assert values[0]>1e-4 and values[1]<3e-9 and values[2]>1e-4
