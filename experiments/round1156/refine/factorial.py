from pathlib import Path
import sys,csv
import numpy as np
from scipy.interpolate import PchipInterpolator
from functools import lru_cache
from energy import energy
sys.path.insert(0,'../../round1108/path')
from scan import scan
t=np.arange(8001);A=.009208151015845567
def loc(name):
 if name.startswith('./'):return Path(name)
 folder,tag=name.rsplit('/',1)
 return Path('../../round'+folder+'/compact/'+tag)
cases={1:[('1123/timestep/rest','1126/axial/axial5'),('1135/confirm/static','1139/fast/axial5'),('1141/space/rest','1141/space/axial'),('1155/joint/rest','./compact/k1')],2:[('1124/overtone/rest','1124/overtone/axial'),('1136/convergence/rest','1136/convergence/axial'),('1142/spatial/rest','1158/arm/k2'),('1149/joint/rest','./compact/k2')]}
def mode(k):
 return (70. if k==1 else 140/(1+np.sqrt(5)),.5 if k==1 else .3,np.sqrt((2-2*np.cos(2*k*np.pi/5))/8))
def angle(x,k):
 j=(k-1)*5;z=x[:,j]+1j*x[:,j+1]
 phi=-np.unwrap(np.angle(z));phi-=phi[0]
 return z,phi
def read(k,path):
 f=loc(path);a=np.load(str(f)+'.npz')
 T,h,dt,v,b=a['params']
 W,speed,m=mode(k);G=1/np.sqrt(1-v*v)
 x=np.load(str(f)+'-modes.npz')['nominal']
 z,phi=angle(x,k);other=angle(x,3-k)[0]
 j=(k-1)*5
 J=-4*(z.conj()*(x[:,j+2]+1j*x[:,j+3])).imag/m/A**2/np.exp(-100/W**2)
 amp=abs(z)/abs(z[0])
 q0=A*.5*np.exp(-50/W**2+(0 if k==1 else 1j*np.pi/7));p0=-1j*m*G*q0
 np.testing.assert_allclose([q0,p0],[z[0],x[0,j+2]+1j*x[0,j+3]],atol=1e-12)
 en=energy(v,h=h,width=W,harmonic=k)
 assert abs(a['total']/en-1)<1e-10
 step=np.diff(phi)
 row=dict(case=path,k=k,v=v,h=h,dt=dt,energy=float(a['total']),E100=np.median(a['energies'][60:,1])/a['total'],step_min=min(step),step_max=max(step),amp_min=min(amp[2000:]),mix_median=np.median(abs(other[6000:])/abs(z[6000:])),hit=sum(J[6000::100]>.1),Jmedian=np.median(J[6000::100]))
 row['usable']=int(row['step_min']>0 and row['step_max']<np.pi and row['amp_min']>.05)
 return phi,row
def slope(x):
 d=t[2000:]-5000
 return d@x[2000:]/(d@d)
def inv(p,q):
 a=PchipInterpolator(p,t,extrapolate=False)(q)
 assert np.isfinite(a).all()
 return a
def stats(x,tar,gap=1000):
 n=0;sq=0.;i0=0
 rec=scan(tar+x,tar,gap)
 for i in range(2000,len(x)):
  j=np.searchsorted(tar,tar[i]+gap)
  if j>=len(tar):break
  z=(x[j:]-x[i])*1.e6/(tar[j:]-tar[i])
  n+=len(z);sq+=z@z
 assert n==rec['n']
 rec['rms']=np.sqrt(sq/n)
 rec['whole']=(x[-1]-x[2000])/(tar[-1]-tar[2000])*1e6
 return rec
def write(file,rows):
 with open(file+'.csv','w') as g:
  q=csv.DictWriter(g,fieldnames=rows[0]);q.writeheader();q.writerows(rows)
def run(k,actual):
 W,v,m=mode(k);s=np.sqrt(1-v*v);target=t*s
 output='k'+str(k)+('-actual' if actual else '-forecast')
 measures=[];slopes=[];records=[]
 def paired(name,p):
  y=inv(*p)
  row=dict(name=name,lab=(slope(p[1])/slope(p[0])/s-1)*1.e6,matched=(slope(p[1])/slope(np.interp(target,t,p[0]))-1)*1.e6)
  slopes.append(row)
  print(name,'lab and matched',row['lab'],row['matched'])
  difference(name,y-target)
  return y
 def difference(name,x):
  for h in [1000,3000]:
   row=stats(x,target,h)
   records.append(dict(name=name,gap=h,**row))
   print(name,h,'worst i j rms whole',row['worst'],row['i'],row['j'],row['rms'],row['whole'])
 def load(r):
  phi=[]
  for i,path in enumerate(cases[k][r]):
   x,row=read(k,path);phi.append(x);measures.append(row)
   assert row['h']==(1. if r<2 else .5) and row['dt']==(.025 if r%2 else .05) and row['v']==i*v
  return np.stack(phi)
 U,B,C=[load(i) for i in range(3)]
 a,b,c=[paired(n,y) for n,y in zip(['original','time','space'],[U,B,C])]
 predicted=B+C-U
 y=paired('phase_forecast',predicted)
 direct=b+c-a
 difference('age_forecast',direct-target)
 difference('forecast_gap',y-direct)
 if actual:
  J=load(3);j=paired('joint',J)
  print('matched forecast error',slopes[-1]['matched']-slopes[-2]['matched'])
  difference('phase_error',j-y);difference('age_error',j-direct)
  for who,p in [('original',a),('time',b),('space',c)]:difference('joint_minus_'+who,j-p)
  for i,name in enumerate(['rest','moving']):
   f=J[i]-predicted[i]
   print('mixed phase',name,max(abs(f)),np.sqrt(np.mean(f[2000:]**2)),f[-1])
  if k==2:
   x=np.fromfile('../../round1149/joint/radial.bin').reshape(8001,10)
   R=angle(x,k)[1];difference('radial_minus_full',inv(R,J[1])-j)
  for order in [2,4]:
   factor=2**order
   def combine(A,T,X,H):return (4*factor*H-4*T-factor*X+A)/(3*(factor-1))
   ex=paired('conditional'+str(order),combine(U,B,C,J))
   e2=combine(a,b,c,j)
   difference('conditional_age'+str(order),e2-target)
   difference('conditional_gap'+str(order),ex-e2)
   difference('interaction'+str(order),ex-inv(*combine(U,B,C,predicted)))
 write(output+'-sensors',measures);write(output+'-intervals',records);write(output+'-slopes',slopes)
if __name__=='__main__':run(int(sys.argv[1]),'--actual' in sys.argv)
