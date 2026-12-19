from jobs import *
import numpy as np,csv
from scipy.interpolate import PchipInterpolator
rows=[];traces=[]
for h in [.125,.0625]:
 for kind in [1,2]:
  if not all(Path(f'data/extra_{h}_{k}.dat').exists() for k in [kind,0]):continue
  q,r=[np.loadtxt(f'data/extra_{h}_{k}.dat') for k in (kind,0)]
  t=q[:,0];assert len(t)==1473 and np.allclose(t,np.arange(1473)/4)
  for o,sensor in [(6,'energy'),(14,'displacement'),(22,'straight')]:
   x=q[:,o]
   assert np.all(x==q[:,o+4])
   if sensor=='straight':assert max(abs(np.diff(x[512:],2)))<1e-10
   v=np.diff(x)*4/np.sqrt(.95)
   if max(abs(v))>=1:
    print(sensor,h,kind,'non-timelike',max(abs(v)));continue
   tau=np.r_[0,np.cumsum(np.sqrt(1-v*v)/4)]
   ages=[];amp=[];steps=[]
   for j in (o+1,o+5):
    phases=[]
    for data in (r,q):
     z=data[:,j]-1j*data[:,j+1]
     ph=np.unwrap(np.angle(z/z[0]))
     amp.append(abs(z/z[0]));phases.append(ph);steps.append(np.diff(ph))
    p,y=phases;assert np.all(np.diff(p)>0)
    age=PchipInterpolator(p,t,extrapolate=False)(y)
    assert np.isfinite(age[:1441]).all()
    ages.append(age)
   if sensor=='energy':
    for z in range(512,1441):
     traces.append([h,kind,t[z],x[z],tau[z]-tau[512],*[a[z]-a[512] for a in ages],q[z,o+3]])
   for end in [208,360]:
    w=np.where((t>=128)&(t<=end))[0]
    i,l=np.where(tau[w][None,:]-tau[w][:,None]>=32);i=w[i];l=w[l]
    def rate(z):return 1e6*(z[l]-z[i])/(tau[l]-tau[i])
    def peak(z):return z[np.argmax(abs(z))]
    speed=np.polyfit(t[w],x[w],1)[0]/np.sqrt(.95)
    e,f=[rate(a-tau) for a in ages];gap=f-e
    bad=(abs(e)>500)|(abs(f)>500)|(abs(gap)>500)
    rec=dict(h=h,kind=kind,sensor=sensor,end=end,speed=speed,first=peak(e),second=peak(f),gap=peak(gap),bad=bad.sum(),n=len(i),ret=min(q[w,o+3]),amp=np.min(np.array(amp)[:,:w[-1]+1]),minstep=np.min(np.array(steps)[:,:w[-1]]),maxstep=np.max(np.array(steps)[:,:w[-1]]),age=tau[w[-1]]-tau[w[0]],k1=ages[0][w[-1]]-ages[0][w[0]],k2=ages[1][w[-1]]-ages[1][w[0]])
    rec['pass']=int(speed>.14 and not bad.any() and rec['ret']>.5 and rec['amp']>.05 and rec['minstep']>0 and rec['maxstep']<np.pi)
    rows.append(rec)
    print(h,kind,sensor,end,*[round(rec[k],5) for k in ['first','second','gap','ret','age','k1','k2','pass']])
if len(rows)==24:
 with open('long.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 with open('traces.csv','w') as f:
  w=csv.writer(f);w.writerow(['h','kind','t','position','proper','first','second','retention']);w.writerows(traces)
