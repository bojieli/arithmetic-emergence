from unequal import *
rng=random.Random(28317)
def vectorize(n):return tuple(complex(rng.uniform(-1,1),rng.uniform(-1,1))for i in range(n))
def energy_jac(t,P,x,U):
 v=[chi(t,a,U)for a in P]
 q=[inner(U,rev(T))for T in v]
 y=tuple(a*b.real for a,b in zip(x,q))
 z=rev(plus(*(vector(T,abs(b)**2)for b,T in zip(x,v))))
 return inner(x,y).real,y,z,max(abs(a.imag)for a in q)
err=[0]*4
for tag,(info,d) in panel():
 for t in info:
  p=[weighted(t,d,j)for j in (0,1)]
  err[0]=max(err[0],length(plus(plus(*p),repairunit(t,d),-1)))
  x=vectorize(2);U=vectorize(10)
  E,y,z,im=energy_jac(t,p,x,U)
  err[1]=max(err[1],im)
  for i in (0,1):
   dx=vectorize(2)if i else (0j,)*2
   dU=vectorize(10)if not i else (0j,)*10
   # Each one-variable restriction is quadratic, so centered differences are algebraically exact.
   vals=[energy_jac(t,p,plus(x,dx,s),plus(U,dU,s))[0]for s in (1,-1)]
   err[i+2]=max(err[i+2],abs((vals[0]-vals[1])/2-2*(inner(dU,z)+inner(dx,y)).real))
print('slot_sum imaginary tensor_gradient scalar_gradient')
print(*['%.8g'%x for x in err]);assert max(err)<1e-10
