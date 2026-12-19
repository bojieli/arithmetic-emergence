import json
from fractions import Fraction as F
for site,s in json.load(open('certificate.json')).items():
 a=[[F(x) for x in row] for _,_,row in s['support']]
 assert len(a)==9
 m=[list(col)+[F(i==8)*-1] for i,col in enumerate(zip(*a)) if i<9]
 for i in range(9):
  j=next(j for j in range(i,9) if m[j][i])
  m[i],m[j]=m[j],m[i]
  m[i]=[x/m[i][i] for x in m[i]]
  for k in range(9):
   if k!=i:m[k]=[x-m[k][i]*y for x,y in zip(m[k],m[i])]
 d=[row[-1] for row in m]
 assert min(d)>=0 and sum(d)==1
 assert all(sum(w*r[j] for w,r in zip(d,a))==0 for j in range(8))
 lower=-sum(w*r[-1] for w,r in zip(d,a))
 assert abs(float(lower)-s['lower'])<1e-8
 print(site,float(lower),lower>F(1,20))
