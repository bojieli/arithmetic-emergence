from jobs import *
import numpy as np, io,csv
from scipy.interpolate import PchipInterpolator
q=np.loadtxt(io.BytesIO(subprocess.check_output(['./central','2','12','1','.25','4','1','128','96','1','1'])))
r=np.loadtxt('../../round1211/together/data/0.25_4_1_1_1.dat')
print('Five-label replay max by column',np.max(abs(q[:,:14]-r),axis=0))
assert np.max(abs(q[:,:14]-r))<1e-9
records=[]
for h,d,a,sign,kind in tasks():
 q=np.loadtxt(name(h,d,a,sign,kind))
 r=np.loadtxt(name(h,d,a,sign,0))
 t=q[:,0]
 assert np.isfinite(q).all()
 assert max(abs(q[0,[7,11]]-.009208151015845567*.5*a*np.array([1,sign])))<1e-14
 assert max(abs(q[0,[8,12,14,15]]))<1e-13
 def phase(q,k):
  z=q[:,k]+1j*q[:,k+1]
  return -np.unwrap(np.angle(z/z[0]))
 def measure(k):
  th=phase(r,k)
  return PchipInterpolator(th,t)(phase(q,k))
 i,j=512,832
 def span(s):return s[j]-s[i]
 def mean(k):return span(phase(r,k))/80
 tau=np.sqrt(.25**2-np.diff(q[i:j+1,6])**2/.95).sum()
 records.append(dict(h=h,d=d,a=a,sign=sign,kind=kind,path=tau,ordinary=span(measure(7)),central=span(measure(11)),rest1=mean(7),restC=mean(11),maxMiss=max(q[:,15]),maxMean=max(abs(q[:,14])),maxwork=max(abs(q[:,1]-q[0,1]-q[:,2]))/q[0,1]))
with open('verify.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=records[0]);w.writeheader();w.writerows(records)
