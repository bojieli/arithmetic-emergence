from free import *
from scipy.fft import fft,fftfreq
from scipy.interpolate import CubicSpline
def read(f):return list(csv.DictReader(open(f+'.csv')))
def jet(K,W,moving,corr,X):
 V=v*moving;G=g if moving else 1.;m=mass(K)
 s=G*X;T=-V*s/B;U=np.exp(-1j*m*T);F=np.exp(-s**2/(2*W**2))
 F1=-s/W**2*F;F2=(s*s-W**2)/W**4*F;F3=(3*s*W**2-s**3)/W**6*F
 q=F*U;P=G*(-1j*m*F-V*F1)*U
 if corr==1:P+=1j*B*F2*U/(2*G*m)
 if corr==2:
  h=lambda w:1j*(w*np.exp(-1j*m*w)-np.sin(m*w)/m)
  dh=(h(T+1e-4)-h(T-1e-4))/2e-4
  q+=B/(2*m)*F2*h(T)
  P+=G*B/(2*m)*(F2*dh-V*F3*h(T))
 return q,P
def spec(K,W,moving,corr):
 X=np.arange(-160,160,.25)
 q,P=jet(K,W,moving,corr,X)
 k=2*np.pi*fftfreq(len(X),.25);om=np.hypot(mass(K),np.sqrt(B)*k)
 phasefac=np.exp(1j*k*160)/len(k)
 aq=fft(q)*phasefac;ap=fft(P)*phasefac
 return (np.exp(1j*np.outer(t,k*moving*v))*(np.cos(np.outer(t,om))*aq+np.sin(np.outer(t,om))*ap/om)).sum(1)
def paired(j,a,W,b,r,files=path):
 out=[]
 for name,(i,k) in codes.items():
  age=[]
  for K in [1,2]:
   def get(M,c):
    q=np.load(files(j,a,M,b,r,K,c,W))['q']
    return q[:,0],-np.unwrap(np.angle(q[:,1]+1j*q[:,2]))
   T,x=get(0,i);T,y=get(1,k)
   age.append(PchipInterpolator(x,T)(y))
  tau=T/g;d=age[1]-age[0]
  p,q=np.where(tau[None,:]-tau[:,None]>=20)
  z=1e6*(d[q]-d[p])/(tau[q]-tau[p]);l=np.argmax(abs(z))
  out.append(dict(h=2.**-j,A=a,W=W,edge=b,div=r,case=name,whole=1e6*d[-1]/tau[-1],peak=z[l],i=T[p[l]],j=T[q[l]],rms=np.sqrt(np.mean(z*z)),bad=sum(abs(z)>500)))
 return out
if __name__=='__main__':
 table=[]
 for j,a,m,b,r,K,c,W in tasks():
  if m or c or K!=1:continue
  table+=paired(j,a,W,b,r)
 save('pairs',table)
 print('Max free absolute complex waveform errors')
 for K in (1,2):
  for m in (0,1):
   for c in range(2+m):
    delta=max(abs(spec(K,12,m,c)-np.exp(-1j*0)*free(K,12,m,c,192)))
    print(K,m,c,delta)
    assert delta<1e-9
 for j,a,m,b,r,K,c,W in tasks():
  d=np.load(path(j,a,m,b,r,K,c,W))['q']
  q,p=jet(K,W,m,c,np.array([0.]))
  y=2*(d[0,1:5:2]+1j*d[0,2:5:2])/(a*.009208151015845567)
  assert max(abs(y-np.array([q[0],p[0]])))<1e-9
 print('all launch center fields and velocities verified')
 rates=read('rates');fields=read('fields')
 print('all launches',len(fields),'max drift',max(float(row['drift']) for row in fields),'min retention',min(float(row['local']) for row in fields),'min current',min(float(row['current']) for row in fields))
 print('all ratios min amp / min & max step',min(float(row['amp']) for row in rates),min(float(row['stepmin']) for row in rates),max(float(row['stepmax']) for row in rates))
 for K in (1,2):
  for name in codes:
   def most(j,edge=1,div=8,A=1):return next(float(row['peak']) for row in rates if row['K']==str(K) and row['A']==str(A) and row['W']=='12' and row['h']==str(2.**-j) and row['edge']==str(edge) and row['div']==str(div) and row['case']==name)
   p=[most(j) for j in (3,4,5)]
   def weak_ages(j):
    def get(M,c):
     q=np.load(path(j,.015625,M,1,8,K,c,12))['q']
     return -np.unwrap(np.angle(q[:,1]+1j*q[:,2]))
    i,k=codes[name]
    return PchipInterpolator(get(0,i),t)(get(1,k))
   we=(4*weak_ages(4)-weak_ages(3))/3
   i,k=np.where(t[None,:]-t[:,None]>=20*g)
   w=1e6*((we[k]-we[i])*g/(t[k]-t[i])-1)
   weak=w[np.argmax(abs(w))]
   def ff(W,k):return next(float(y[k]) for y in read('free') if y['K']==str(K) and y['case']==name and y['W']==str(W))
   print('k,case,peak,leading power,dt sensitivity,edge effect,weak extrap,free,phase width order',K,name,*p,np.log2(abs((p[0]-p[1])/(p[1]-p[2]))),most(3)-most(3,div=16),most(3)-most(3,edge=0),weak,ff(12,'peak'),np.log2(ff(384,'phase')/ff(768,'phase')))
