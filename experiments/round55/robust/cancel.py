from decimal import Decimal as N,getcontext
getcontext().prec=60
def f(x):return x*abs(x).ln() if x else N(0)
def d(x):return abs(x).ln()+1
def g(t,a,s,F=f):return F(t+a+s)-F(t+a)-F(t+s)+F(t)
def solve(u,v):
 a=N('.01');b=N('.02')
 for j in range(60):
  if abs(u)>4 or abs(v)>4:return
  p,q=[g(u,a,s)+g(v,b,s) for s in [1,-1]]
  if max(abs(p),abs(q))<N('1e-47'):return (u/100,v/100)
  i,k=[g(u,a,s,d) for s in [1,-1]]
  l,m=[g(v,b,s,d) for s in [1,-1]]
  u,v=u+(q*l-p*m)/(i*m-k*l),v+(p*k-q*i)/(i*m-k*l)
for i in range(1,40):
 for j in range(1,40):
  try:r=solve(N(i)/10,-N(j)/10)
  except ArithmeticError:continue
  if r:break
 if r:break
u,v=N('.87306967156727'),N('-.60389365199177')
a,b=N('.01'),N('.02')
p,q=[g(u,a,s)+g(v,b,s) for s in [1,-1]]
i,k=[g(u,a,s,d) for s in [1,-1]]
l,m=[g(v,b,s,d) for s in [1,-1]]
print(r,p,q,i,k,l,m,max(abs(m)+abs(l),abs(i)+abs(k))/abs(i*m-k*l))
