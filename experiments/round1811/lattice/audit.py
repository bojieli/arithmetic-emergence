import numpy as np
from pathlib import Path
def read(scale,amp):
 a=np.loadtxt('phase-'+scale+'-.125-'+amp+'.txt')
 z=a[:,9:13:2]+1j*a[:,10:13:2]
 p=np.angle(z[1:]*np.conj(z[:-1]))
 assert p.min()>0
 return np.cumsum(p,axis=0),a[1000:4601,-1]
t=np.arange(500,2300.1,.5)
for amp in ['.02','-.02']:
 ages=[];refs=[]
 for s in ['1.25','1.5']:
  u,_=read(s,'0')
  rate=(u[999]-u[199])/400
  p,r=read(s,amp)
  age=(p[999:4600]-p[999])/rate
  def shift(x):return float(amp)*576*np.maximum(0.,1-((x-1200)/576)**2)**6/(12/np.sqrt(11)*(10/11)**5)
  ref=t+.5*(shift(t-r/np.sqrt(.95/4))+shift(t+r/np.sqrt(.95/4)))
  ages.extend(age.T);refs.extend([ref,ref])
 best=(0,)
 for i in range(4):
  for j in range(i):
   y=ages[i]-ages[j];x=(refs[i]+refs[j])/2
   for k in range(len(t)-64):
    v=np.abs(y[k+64:]-y[k])*1e6/(x[k+64:]-x[k])
    m=v.argmax();best=max(best,(float(v[m]),i,j,t[k],t[k+64+m]))
 expected=next(float(r.split()[9]) for r in Path('summary.txt').read_text().splitlines() if r.split()[:4]==['.125','0.5',amp,'2'])
 print(amp,best,expected)
 assert abs(best[0]-expected)<1e-5
