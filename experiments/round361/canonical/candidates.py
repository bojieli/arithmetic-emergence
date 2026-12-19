import numpy as np,math,json
N=200
tau=math.tau
idx=np.arange(5)
def solve(r,x):
 H=np.diag(4-2*np.cos(r*tau*idx/5)).astype(complex)
 H[idx,(idx+1)%5]=-np.exp(1j*x)
 H[idx,(idx-1)%5]=-np.exp(-1j*x)
 a,U=np.linalg.eigh(H)
 return np.sqrt(a),U
def options(r):
 rows=[]
 for m in range(-20,20):
  p=tau*m/N
  u,V=solve(r,p)
  for n in range(6,23):
   k=tau*n/N;w=2*math.sin(k/2)
   v,W=solve(r,p-k)
   for i in range(1,5):
    for j in range(i):
     z=np.vdot(W[:,j],V[:,i])
     if abs(z)<.15:continue
     rows.append((float(abs(u[i]-v[j]-w)),m,n,i,j,float(abs(z))))
 return sorted(rows)
obs={}
with open('launch.dat','w')as f:
 for r in [1,2]:
  rows=options(r);obs[r]=rows[:20]
  gap,m,n,i,j,ov=rows[0];p=tau*m/N;k=tau*n/N
  u,V=solve(r,p);v,W=solve(r,p-k)
  z=np.vdot(W[:,j],V[:,i])
  A=V[:,i]*z.conjugate()*np.sqrt(5)/abs(z);B=W[:,j]*np.sqrt(5)
  print(r,p,k,u[i],v[j],ov,file=f)
  for x,y in zip(A,B):print(x.real,x.imag,y.real,y.imag,file=f)
json.dump(obs,open('candidates.json','w'),indent=1)
