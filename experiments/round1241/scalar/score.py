from shell import *
from scipy.interpolate import PchipInterpolator
from csv import DictWriter
def phase(q):
    z=q[:,5:8:2]+1j*q[:,6:9:2]
    z=z/z[0]
    ph=np.unwrap(np.angle(z),axis=0);ph-=ph[0].copy()
    return ph,np.min(abs(z)),np.min(np.diff(ph,axis=0)),np.max(np.diff(ph,axis=0))
rows=[]
for key in cases():
 h,d,b=key
 if not b or not file(key).exists():continue
 q=np.load(file(key))['q'];t=q[:,0]
 w=(t>=280)&(t<=460)
 if d<0:
    print('empty',h,d,'plateau ppm',max(abs(q[w,-1]-b))*1e6,'transition ppm',max(abs(q[:,-1]-b*S((t-112)/abs(d))))*1e6)
    continue
 rest=np.load(file((h,0,0)))['q']
 P,amp,lo,hi=phase(q);H,ar,lr,hr=phase(rest)
 assert min(lo,lr)>0 and max(hi,hr)<np.pi
 ages=np.array([PchipInterpolator(H[:,j],rest[:,0],extrapolate=False)(P[:,j]) for j in range(2)])
 assert np.isfinite(ages).all()
 tau=t+b*(integral(t,d) if d else t)
 i,k=np.where((tau[None,:]-tau[:,None]>=32-1e-10)&w[:,None]&w[None,:])
 def errs(i,k):
    a,b=(ages[:,k]-ages[:,i])/(tau[k]-tau[i])-1
    return np.array([a,b,b-a])*1e6
 a,j=560,920
 peak=np.max(abs(errs(i,k)),axis=1)
 row=dict(h=h,d=d,b=b,amp=min(amp,ar),lo=min(lo,lr),hi=max(hi,hr),ret=min(q[:,3]/q[:,2]),launch=min(q[:,3]/q[0,2]),rest=min(rest[:len(t),3]/rest[0,2]),n=len(i),bad=sum(np.max(abs(errs(i,k)),axis=0)>500))
 for label,values in [('long',errs(a,j)),('peak',peak),('age',ages[:,j]-tau[j])]:
    for idx,u in enumerate(values):row[label+str(idx)]=u
 rows.append(row)
 print(h,d,b,'peaks',np.round(peak,2),'long',np.round(errs(a,j),2),'age460',np.round(ages[:,j]-tau[j],4),'fraction',round(row['launch'],4))
if len(rows)==18:
 with open('scores.csv','w') as f:
    out=DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
