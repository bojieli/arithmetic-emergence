import json,cmath,math
data=json.load(open('distance.json'))
for j,r in json.load(open('cover.json')):
 s=next(rr for jj,rr in data if jj[:7]==j[:7] and jj[7]==80 and jj[8:]==j[8:])
 assert len(r)==141 and j[7]/2>9+2.5+14*14
 def label(z):return None if abs(z)<=1e-12 else 3*round(5*cmath.phase(z*z)/math.tau)%5
 err=[]
 for x,y in zip(r,s):
  assert x[0]==y[0]
  a,b=[complex(*t[1:3])for t in (x,y)]
  assert label(a)==label(b)
  err.append(abs(a-b))
 print(j[2:4],max(err))
 assert max(err)<1e-16
