from run import *
from scipy.interpolate import PchipInterpolator
import csv
S=np.polynomial.Polynomial([0,0,0,10,-15,6]).integ()
t=np.arange(1025)/4;c=np.sqrt(.95)
x=np.clip((c*t-96)/32,0,2)
J=np.where(x<=1,S(x),2*S(1)-S(2-x))*32/c
out=[]
for L,fine,d,delta,form in cases():
 if not delta or not name(L,fine,d,delta,form).exists() or not name(L,fine,d,0,0).exists():continue
 q,r=[np.load(name(L,fine,d,u,v))['z'] for u,v in [(delta,form),(0,0)]]
 tau=t+2*delta*J
 errors=[];amp=1;mn=100;mx=0
 for o in [2,4]:
  def phase(y):
   global amp,mn,mx
   z=y[:,o]-1j*y[:,o+1];p=np.unwrap(np.angle(z))
   amp=min(amp,min(abs(z)));mn=min(mn,min(np.diff(p)));mx=max(mx,max(np.diff(p)))
   return p
  p=phase(q);rest=phase(r)
  age=PchipInterpolator(rest,r[:,0],extrapolate=False)(p[::L]);assert np.isfinite(age).all()
  errors.append(age-tau)
 for start in [0,200]:
  w=np.where(t>=start)[0]
  i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10);i=w[i];j=w[j]
  def rates(y):return (y[j]-y[i])*1e6/(tau[j]-tau[i])
  def peak(z):return z[abs(z).argmax()]
  e,f=map(rates,errors)
  rec=dict(L=L,fine=fine,div=d,delta=delta,form=form,start=start,first=peak(e),second=peak(f),gap=peak(f-e),offset1=L*errors[0][960],offset2=L*errors[1][960],bad=sum(np.maximum.reduce([abs(e),abs(f),abs(f-e)])>500),n=len(i),amp=amp,minstep=mn,maxstep=mx)
  out.append(rec)
  if start==0 and (fine or d==2):print(*[round(v,6) for v in rec.values()])
if len(out)==82:
 with open('scores.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
