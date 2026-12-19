from pathlib import Path
s=Path('body.cpp').read_text()
s=s[:s.index('void step5')]+s[s.index('int main('):]
s=s[:s.index('  if(n%lround')]+'''
  for(int j=0;j<N*L;j++)u[j]=F.f[j]*(2+F.f[j]);
  graph(u,m);
  for(int j=0;j<N*L;j++)u[j]=.5*(1+F.f[j])*m[j];
  if(n%lround(.2/dt)==0){
    double a[4]={};
    for(int k=0;k<N;k++)for(int i=0;i<4;i++)a[i]-=wt[k]/125.*(150+50*i)*F.f[k*L+lround((150+50*i)/h)];
    fwrite(a,8,4,stdout);
  }
  if(n%lround(1./dt)==0){
   for(int i=0;i<L;i++)inc[i]=0;
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)inc[i]+=wt[k]/125.*u[k*L+i];
   fwrite(inc.data(),8,L,stdout);
  }
  F.step(u,n);
 }
}
'''
Path('charge.cpp').write_text(s)
s=Path('run.py').read_text().replace('w=int(sys.argv[4]);T=w+550','w=150;T=1150').replace("'./body'","'./charge'")
s=s[:s.index('z=np.frombuffer')]+"""a=np.frombuffer(q,'d')
z=a[:-4-L].reshape(T,20+L)
q=np.vstack([np.hstack([z[:,:4],z[:,4+L:]]).reshape(-1,4),a[-4-L:-L]])
f=np.vstack([z[:,4:4+L],a[-L:]])
r=np.arange(L)*h
t=np.arange(T+1)
from scipy.integrate import simpson
W=[150,300,450,600]
imp=np.empty((len(W),T+1))
for j,w in enumerate(W):
 def step(x):
  u=np.clip((x-225)/w,0,1)
  return u**3*(10+u*(-15+6*u))
 for i in range(T+1):
  imp[j,i]=simpson(f[i]*r*.5*(step(i+r)-step(i-r)),x=r)
np.savez_compressed(f'charge{tag}_{h}_{dt}.npz',q=q,imp=imp)
"""
Path('charge.py').write_text(s)
