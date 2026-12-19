from law import *
import random
rng=random.Random(331)
errors={}
def check(key,value):
 errors[key]=max(errors.get(key,0),abs(value))
def gap(n,p):return 2*(cos(p[0])-z(metric(n,p[1:])[0]))/(.8/n)**2
for n in (1,4,16,128):
 for j in range(45):
  p,q=[tuple(rng.uniform(-pi,pi)for _ in range(4)) for _ in range(2)]
  l,Z,L,D,E,O=feat(n,p[1:])
  check('sos λ',l-metric(n,p[1:])[0])
  check('sos C',dot(D,D)+l-C)
  V=featurevector(n,p[1:])
  check('features',dot(V,V)-1)
  a,b=feat(n,p[1:]),feat(n,q[1:])
  W=featurevector(n,q[1:]);x=terms(a,b)
  check('factored',pair(x,x)-dot(sub(V,W),sub(V,W)))
  for mode in range(4):
   y,d,v,w=raw(n,p,q,mode)
   yy=raw(n,q,p,mode)[0]
   scale=max(1,max(abs(t)for row in y for t in row))
   check('exchange',max(abs(y[i][k]-yy[i][k]) for i,k in product(range(4),repeat=2))/scale)
   for i in range(4):
    r=dot(d,y[i])-w*(gap(n,p)-gap(n,q))*v[i]/4
    check('divergence',r/(scale*max(map(abs,d))))
   H=.8/n
   p0=__import__('math').acos(Z)
   q0=-__import__('math').acos(b[1])
   T,d,v,w=raw(n,(p0,*p[1:]),(q0,*q[1:]),mode)
   check('density',T[0][0]*2*H*H-w*(sin(p0)*sin(q0)+dot(V[1:],W[1:])))
print(errors)
assert max(errors.values())<1e-10
