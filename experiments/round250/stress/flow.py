from core import *
import json
def experiment(L):
 e=100/L
 p=[i*tau/L for i in (2,5,9,4)]
 def link(i,s):return shape(features(0,0,e,(p[i],0,0))[0])[2]*(cos(s*p[i])-1)
 def cross(i,j):return link(i,1)*link(j,5)-link(i,5)*link(j,1)
 a=[cross((i+1)%3,(i+2)%3) for i in range(3)]
 a=[v/hypot(*a) for v in a]
 terms=[(mode(0,0,e,(s*x,0,0),-t),(a[i] if i<3 else -s*t)/4)for i,x in enumerate(p) for s in (-1,1) for t in (-1,1)]
 density=flux=mean=0
 for u,b in terms:
  for v,c in terms:
   S=kernel(0,0,e,u,v)[0]
   density+=b*c*S[0][0]
   if u[1]==-v[1]: mean+=b*c*S[0][0]
   flux+=b*c*S[0][1]*cos((u[0]+v[0])/2)*cos((u[1]+v[1])/2)
 # Independent inference from positive densities alone, using zero spatial mean current.
 # Each spatial frequency has purely standing waves, hence zero mean face flux.
 def rho(x,n):
  f=[0j]*13
  for u,b in terms:
   V=features(0,0,e,u[1:])[2]
   for i,z in enumerate([1j*sin(u[0])]+V[1:]):f[i]+=b*z*exp(1j*(n*u[0]+x*u[1]))
  return sum(abs(z)**2 for z in f)/(2*(.8*e)**2)
 # Average face current at times +/- .5. Reconstruct up to constant by cumulative sum.
 face=[];j=0
 for x in range(L):
  j-=(rho(x,1)-rho(x,-1))/8
  face.append(j)
 independent=(face[0]+face[-1])/2-sum(face)/L
 assert abs(independent-flux)<2e-12
 return dict(reconstructed=independent,L=L,a=a,density=density,mean=mean,flux=flux,ratio=flux/mean)
rows=[experiment(100*2**i) for i in range(6)]
for row in rows: print(row)
open('flow.json','w').write(json.dumps(rows,indent=2))
