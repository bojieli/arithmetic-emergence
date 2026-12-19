"""Compare individual signed inverse interval errors on identical nominal windows."""
import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
def signal(tag):
 x=np.load(tag+'-modes.npz')['nominal']
 q=x[:,5]+1j*x[:,6]
 return -np.unwrap(np.angle(q))+np.angle(q[0])
s=np.sqrt(.8)
t=np.arange(8001)
rest=signal('../../round1148/space/compact/rest')
decode=PchipInterpolator(rest,t,extrapolate=False)
d={}
for i in [1182,1185,1195]:
 tag='../../round'+str(i)+'/heavy/compact/heavy'
 age=decode(signal(tag))
 assert np.isfinite(age).all()
 d[i]=age-t*s
 print(i,'E0',float(np.load(tag+'.npz')['total']))
def calc(d,start,end):
 n=int(np.ceil(1000/s));peak=(-1.,);total=0;rms=0;bad=0
 for i in range(start,end+1-n):
  j=np.arange(i+n,end+1)
  e=1e6*(d[j]-d[i])/(s*(j-i))
  k=abs(e).argmax()
  peak=max(peak,(abs(float(e[k])),i,int(j[k]),float(e[k])))
  total+=len(e);rms+=np.dot(e,e);bad+=sum(abs(e)>500)
 return peak,np.sqrt(rms/total),bad,total
for start,end in [(2000,8000),(2000,5000),(5000,8000)]:
 print('span',start,end)
 for i in d:
  print(i,calc(d[i],start,end))
 for i in [1182,1185]:
  print('1195 minus',i,calc(d[1195]-d[i],start,end))
