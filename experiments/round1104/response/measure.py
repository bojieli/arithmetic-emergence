import numpy as np
import sys
sys.path.insert(0,'../../round1099/commute')
from scan import direct,walk,bit
w,cc,_=walk(direct,12000)
starts=[p for j,p,_ in cc if j and bit(j-1)==0]
blocks={v-u:np.array(w[u:v]) for u,v in zip(starts,starts[1:])}
assert set(blocks)=={500,1000,1500}
g=np.arange(125);x=g//5;y=g%5
xp=(g+5)%125;yp=x*5+(y+1)%5
xm=(g-5)%125;ym=x*5+(y-1)%5
def M(a):return (4*a-a[:,xp]-a[:,xm]-a[:,yp]-a[:,ym])/8
mu=(1-np.cos(2*np.pi/5))/4
ranks=np.array([(i,j) for i in range(25) for j in range(5) if abs((2-np.cos(2*np.pi*i/25)-np.cos(2*np.pi*j/5))/4-mu)<1e-12])
print('mass',mu,'pairs',ranks.tolist())
assert len(ranks)==4
V=np.array([np.sqrt(2)*f(a*2*np.pi/5) for a in [x,y] for f in [np.cos,np.sin]]).T
assert np.max(abs(M(V.T)-mu*V.T))<1e-14 and np.allclose(V.T@V/125,np.eye(4))
table=np.random.default_rng(718).permutation(np.repeat([81,169,324,484,841],25))/400
c2=1/np.mean(1/table)
def center(a):return a-a.mean(axis=0)
def D(a):return a-np.roll(a,1,axis=0)
def Dt(a):return a-np.roll(a,-1,axis=0)
def experiment(word):
 L=len(word);t=(2.5/L)**2
 assert np.all(np.bincount(word)==L//125)
 assert all(v in (xp[u],yp[u]) for u,v in zip(word,np.roll(word,-1)))
 b=table[((word[:,None]//5+x)%25)*5+(word[:,None]+y)%5]
 gamma=4*b.min()*np.sin(np.pi/L)**2/t
 assert gamma>1.
 def inv(v):
  q=-np.roll(np.cumsum(center(v),axis=0),1,axis=0)
  q-=c2*(q/b).mean(0)
  return center(np.cumsum(q/b,axis=0))
 def solve(v,m,t):
  z=center(np.cumsum(c2/b-1,axis=0))*v
  u=z
  for it in range(100):
   nxt=z-inv(t*(M(u)-m*u))
   err=np.max(abs(nxt-u))
   u=nxt
   if err<2e-11:break
  F=b*(v+D(u))
  residual=Dt(F)+t*(M(u)-m*u)
  eps=np.max(abs(residual))
  assert eps<1e-8 and err<1e-9,(eps,err)
  return u,F.mean(0),np.mean(residual**2)/(t*(gamma-m))
 z,F,loss=solve(1,0,t)
 K=F.mean()
 ax,ay=[t*np.mean((z-z[:,p])**2)/(8*K) for p in (xp,yp)]
 alpha=ax+ay
 step=.001
 fd=(solve(1,0,t*(1+step)**2)[1].mean()-solve(1,0,t*(1-step)**2)[1].mean())/(4*step*K)
 assert abs(fd-alpha)<.01*alpha
 cols=[solve(v,mu,t) for v in V.T]
 C=V.T@np.array([v[1] for v in cols]).T/125
 assert np.max(abs(C-C.T))<1.e-10
 delta=1-np.cos(2*np.pi/5)
 trial=np.array([1-delta*ax,1-delta*ay])
 observed=np.array([np.trace(C[:2,:2]),np.trace(C[2:,2:])])/(2*K)
 assert np.all(observed<=trial+1e-11)
 pp=lambda a:1e6*(1-np.sqrt(a))
 print(L,'neutral',np.sqrt(K),'bias',-pp(K/c2),'alpha x,y,fd',*(1e6*np.array([ax,ay,fd])),'bound',*pp(trial),'RMS lag',*pp(observed),'eig lags',*pp(np.linalg.eigvalsh(C)/K),'loss',loss+sum(v[2] for v in cols),flush=True)
for k in sorted(blocks): experiment(blocks[k])
for k in [2,4]:experiment(np.tile(blocks[500],k))
