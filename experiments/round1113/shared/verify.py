from model import *
from itertools import product
both=cases[0][:-1]+cases[1][:-1]
for name in ['union343','controlled359']:
 d=np.load(name+'.npz');x,y=d['x'],d['y']
 assert np.all(np.diff(x)>0) and np.all(np.diff(y)>=0)
 if name.startswith('controlled'):
  assert min(np.diff(y)-2*np.diff(x))>-1.e-8 and max(np.diff(y)-3*np.diff(x))<1.e-8
 for tag in both:
  p,t=get(tag)
  k=np.searchsorted(x,p)
  assert np.array_equal(x[k],p)
  vals=y[k]
  n=0;mx=0
  for i in range(len(p)):
   j=np.searchsorted(t,t[i]+1000.)
   if j>=len(t):break
   mx=max(mx,max(abs(np.array([np.min((vals[j:]-vals[i])/(t[j:]-t[i])),np.max((vals[j:]-vals[i])/(t[j:]-t[i]))])-1))*1e6)
   n+=len(t)-j
  print(name,tag,n,mx)
  assert mx<float(name[-3:])+1.e-5
# Independently construct simple interval nesting witnesses at 335 ppm
p,t=get('symr');q,s=get('tmatch')
for pp,tt,qq,ss,outer in [(p,t,q,s,'symr'),(q,s,p,t,'tmatch')]:
 a=np.searchsorted(pp,qq,'right')-1;b=np.searchsorted(pp,qq)
 for i in range(len(ss)):
  if a[i]<0:continue
  start=max(np.searchsorted(ss,ss[i]+1000.),np.searchsorted(b,np.searchsorted(tt,tt[a[i]]+1000.)))
  stop=np.searchsorted(b,len(pp))
  if start>=stop:break
  A=tt[b[start:stop]]-tt[a[i]];B=ss[start:stop]-ss[i]
  ratio=1e6*(B-A)/(A+B)
  if np.max(ratio)>335:
   z=ratio.argmax();j=start+z
   print('witness',outer,a[i]+2000,b[j]+2000,i+2000,j+2000,qq[i]-pp[a[i]],pp[b[j]]-qq[j],A[z],B[z],ratio[z])
   raise SystemExit
raise AssertionError('No simple witness')
