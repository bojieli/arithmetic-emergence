from estimate import *
def demod(x,ph,width=65,K=1,n=2):
 s=np.arange(width)
 y=[];dy=[];osc=[]
 for j in range(450,len(x)):
  k=s+min(j-width//2,len(x)-width)
  u=2*(k-j)/width
  p=np.vander(u,n+1,increasing=True)
  a=[p]
  for l in range(1,K+1):
   q=(ph[k]-ph[j])*l*2
   a.extend([p*np.sin(q)[:,None],p*np.cos(q)[:,None]])
  A=np.hstack(a)
  b=np.linalg.lstsq(A,x[k],rcond=None)[0]
  y.append(b[0]);dy.append(2*b[1]/width);osc.append(b[2*n+2])
 z=lambda arr:np.r_[np.zeros(450),arr]
 return z(y),z(dy),z(osc)
def get(D,tag,j=1):
 f=root/f'uniform_{tag[0]}w{D}_.04_1080_2'
 rec=np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0,j]
 return rec[:,3]/c,rec[:,6]
def compare(D,j,args,src=False):
 x=[];v=[];osc=[];X=[];V=[]
 for tag in ['weak','mixed']:
  p,ph=get(D,tag,j)
  shift,vel,r=demod(p,ph,*args)
  a,b,_=point(D,tag)
  x.append(shift);v.append(vel);osc.append(r);X.append(a);V.append(b)
 x,v,osc,X,V=map(np.array,[x,v,osc,X,V])
 for l,h in [(720,900),(900,1072),(900,1040)]:
  u=np.arange(l,h+1)
  dif=lambda q:(q[1]-q[0])[u]
  rms=lambda z:np.mean(z**2)**.5
  kin=lambda q:rate(1e6*(np.sqrt(1-q[0]**2)-np.sqrt(1-q[1]**2)),u)
  print(D,j,*args,l,h,*np.round([dif(x)[-1],dif(X)[-1],rms(dif(x-X)),rms(dif(v-V)),kin(v),kin(V),rms(dif(osc))],7))
if __name__=='__main__':
 print('D j width harmonics degree start end xGap endpoint vs point, RMS residual pos/vel, kinetic gap and point, oscillatory rms')
 for D in [200,240,300]:
  for j in [1,0,2]:
   for args in [(65,1,2),(41,1,2),(91,1,2),(65,2,2),(65,1,3),(121,1,3)]:
    if j!=1 and args!=(65,1,2):continue
    compare(D,j,args)
