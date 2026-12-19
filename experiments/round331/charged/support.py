from positive import *
def check(r,axis):
 n=1;N=256;p=(.237,.282,.179);v=tuple(exp(1j*a*a) for a in range(5));i=2
 A=gram(n,r,p,i)
 vals=[[],[]]
 for j in range(N):
  h=tau*(j+.5)/N;q=tuple(x+h*(b==axis)for b,x in enumerate(p))
  X=Y=0j
  for m in range(5):
   Z=gram(n,r,q,m)
   u,t=coeff(r,A,Z);g=inner(Z[1],v)
   X+=t*g;Y+=u*g
  for a,t in zip(vals,[X,Y]):a.append(t/(4*sin(h/2)**2))
 tails=[]
 for V in vals:
  spectrum=[abs(sum(exp(-1j*tau*j*k/N)*a for j,a in enumerate(V)))/N for k in range(N)]
  tails.append(max(spectrum[90:-89])/max(1,max(spectrum)))
 return tails
print('r axis normalized_Qtail normalized_Ytail')
for r,axis in product([1,2],range(3)):
 tails=check(r,axis)
 print(r,axis,*['%.8g'%t for t in tails])
 assert max(tails)<1e-8
