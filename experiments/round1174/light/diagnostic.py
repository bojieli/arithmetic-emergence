"""Secondary failure analysis. Signed increments only, no winding repair."""
from receiver import *
def run(k):
 tag='k'+str(k)
 prefix='axial' if k==1 else 'heavy'
 a,b=[np.load('readings/'+tag+n+'.npz') for n in ['rest',prefix]]
 for mode in ['nominal','direct','causal']:
  n=7987 if mode=='causal' else 8001
  x=b[mode][:n];q=b[mode+'q'][:n]
  d=np.angle(q[:-1]/q[1:]);A=abs(q)/abs(q[0]);v=np.diff(x)
  print(tag,mode,'lowest in scan',2000+A[2000:].argmin(),A[2000:].min(),2000+d[2000:].argmin(),d[2000:].min(),'max speed in scan',max(abs(v[2000:])))
  for name,flag in [('amplitude',A<=.05),('phase',d<=0),('velocity',abs(v)>=1)]:
   i=np.flatnonzero(flag)
   if len(i):print(name,len(i),i[0],i[-1])
  if max(abs(x-t[:n]*V))<24:
   # independently recover at least the problematic events using extra raw support when needed.
   i=2000+A[2000:].argmin()
   print('minimum event',i,'amplitudes',A[i-2:i+3],'steps',d[i-2:i+2],'offset',x[i]-V*i)
  if max(abs(v[2000:]))>=1:continue
  y=a[mode+'q'];p=np.r_[0.,np.cumsum(np.angle(y[:-1]/y[1:]))]
  T=np.r_[0,np.sqrt(1-np.minimum(1.,v*v)).cumsum()]
  R=np.r_[0.,np.cumsum(d)]
  if min(np.diff(p))<=0:continue
  age=PchipInterpolator(p,t,extrapolate=False)(R)
  if not np.isfinite(age[2000:]).all():continue
  for gap in [1000,3000]:
   row=scan(age,T,gap)
   print('diagnostic only',gap,row['worst'],row['i'],row['j'],row['bad'],row['n'],'endpoints',(1e6*((age[-1]-age[2000])/(T[-1]-T[2000])-1)))
if __name__=='__main__':
 for k in sys.argv[1:]:run(int(k))
