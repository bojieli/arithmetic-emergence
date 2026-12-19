import math,random
r=random.Random(1347)
for h in [.5,1]:
 for a in [0,.05,.15,.3,.5]:
  for j in range(25):
   B=.95/1.75**2
   c=lambda i:B/(1+(a if (i+j)%2 else -a))
   u=[0]+[r.uniform(-1,1) for i in range(39)]
   for i in range(1,39):
    assert abs(2/(1/c(i-1)+1/c(i))-B)<1e-15
    force=(c(i-1)*(u[i-1]-u[i]*(i-1)/i)+c(i)*(u[i+1]-u[i]*(i+1)/i))/h**2
    u[0]=0
    def energy(v):
     return .5*(c(i)*(i*u[i+1]-(i+1)*v)**2/(i*(i+1))+(c(i-1)*((i-1)*v-i*u[i-1])**2/(i*(i-1)) if i>1 else 0))/h**2
    if i>=1:assert abs(force+(energy(u[i]+.5)-energy(u[i]-.5)))<1e-12
print('bond gradient and harmonic means verified')
