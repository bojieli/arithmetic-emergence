from speed import *
# sin/cos spectral bound in each reduced axis
w={1-5*j:prod((F(1,5)-k)/(j-k) for k in range(-3,4) if j!=k) for j in range(-3,4)}
T=[[F(1)],[F(0),F(1)]]
for j in range(2,32):T.append(add([F(0)]+scale(T[-1],2),scale(T[-2],-1)))
m=[F(0)]
for i,a in w.items():
 for j,b in w.items():m=add(m,scale(T[abs(i-j)],a*b))
 m=add(m,scale(T[abs(i)],-2*a))
m=add(m,[F(1)])
z=add([F(2)],scale(T[5],-2))
G=add(scale(z,F(1,25)),scale(prodpoly(z,z),F(1,300)))
# enforce |D-1| < 4 G
p=add(scale(prodpoly(G,G),16),scale(m,-1))
for i in range(2):
 assert sum(p)==0
 p=[sum(p[:i]) for i in range(1,len(p))]
def mapx(lo):
 out=[F(0)]
 for c in p[::-1]:out=add(prodpoly(out,[(1+lo)/2,(1-lo)/2]),[c])
 return out
print('reduced interval certificate',positive(mapx(F(809,1000))))
def H(r):
 X=np.roll(np.eye(5),1,axis=1)
 return (np.diag(4-2*np.cos(2*pi*r*np.arange(5)/5))-X-X.T)/8
def bands(r):return np.sqrt(np.maximum(0,np.linalg.eigvalsh(H(r))))
for r in [0,1,2]:
 print('rest',r,bands(r))
for r in [1,2]:
 m0=bands(r)[0]
 for a in [0,2*r%5]:
  det=min(abs(bands(a)-2*m0))
  print('source, output, detuning, radius',r,a,det,det/4)
