from speed import *
def coef(lam):
 return F(1,12)
def proof(lam):
 # T^2 = 4 T - (2 - U^10 - U^-10)
 r=coef(lam)
 w={j:c*lam for j,c in weights('L7').items() if j!=5}
 w.update({5:(1+4*r)/25,10:-r/25})
 assert sum(c*j**2 for j,c in w.items())==1
 assert sum(c*j**4 for j,c in w.items())==0
 a,b=[F(1)],[F(0),F(1)]
 p=[F(0)]
 for j in range(1,max(w)+1):
  p=add(p,scale(add([F(1)],scale(b,-1)),2*w.get(j,0)))
  a,b=b,add([F(0)]+scale(b,2),scale(a,-1))
 def divide(x):
  assert sum(x)==0
  return [sum(x[:i]) for i in range(1,len(x))]
 q=divide(p)
 d=[(i+1)*x for i,x in enumerate(p[1:])]
 rem=add(scale(q,4),scale(prodpoly([1,1],prodpoly(d,d)),-1))
 if lam==F(1,3):
  for i in range(99,-100,-1):
   x=F(i,100);v=evalat(rem,x)
   if v<0:print("fail",lam,"cos",x,"margin",float(v));return
  raise AssertionError
 print('lambda',lam,'r',r,'sixth',sum(c*j**6 for j,c in w.items())/360,'positive',positive(q),'speed',positive(divide(divide(rem))))
for l in [F(1,16),F(1,8),F(1,4),F(1,3)]:proof(l)
