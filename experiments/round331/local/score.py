from statistics import median
from math import isfinite
def load(name,N):
 a=[list(map(float,s.split())) for s in open(name+'.txt')]
 assert len(a)==N and all(isfinite(x)for row in a for x in row)
 return a
a=load('action',72)
for i in range(5,19):
 x=[r[i]for r in a]
 print('action',i,min(x),max(x))
 if i in (5,6,7):assert max(x)<(1e-7 if i==5 else 1e-9)
 if i>=15:assert min(x)>1e-8
a=load('new',100)
for row in load('detector',30):
 assert any(max(abs(x-y)for x,y in zip(row,r))<1e-12 for r in a)
for d in range(5):
 b=[r for r in a if r[0]==d and r[1]==128]
 print('detector',d,[r[4] for r in b],b[2][3])
 assert len(b)==4 and max(r[4]for r in b[2:])<1e-7 and b[2][3]<2e-5
for name,N in [('ward',1152),('blind',1728)]:
 a=load(name,N)
 print(name,'gap',min(r[4]for r in a))
 for pol in (-1,0,1):
  for s in range(3+(name=='blind')):
   def col(n,k):return [r[k]for r in a if r[0]==n and r[1]==pol and r[5]==s]
   m=[median(col(n,9))for n in (32,64,128)]
   control=median(col(128,10))
   print(name,pol,s,*m,max(col(128,9)),control)
   if s in (1,2):
    assert min(m[0]/m[1],m[1]/m[2])>3.5 and control>.001
   else:assert m[2]>.001
