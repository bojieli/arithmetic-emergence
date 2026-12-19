from pathlib import Path
import numpy as np
for p in sorted(Path('.').glob('late*.npz')):
 _,family,_,q,h,dt,R,T=p.stem.split('_')
 z=np.load(p)['z']
 assert len(z)==int(T)+1
 pred=next(x.split() for x in open('uniformdisc.txt') if x.startswith('result '+family+' ') and float(x.split()[2])==float(dt) and float(x.split()[3])==float(h))
 w=float(pred[4]);s=complex(pred[5]);f=s.imag-w
 print(p.stem,'predicted',s,w)
 t=np.arange(10000);win=np.hanning(10000);win/=win.sum()
 trace=[]
 for start in range(0,int(T),10000):
  a=z[start:start+len(t)]
  def freq(weight):
   y=a*np.exp(-1j*t*weight)
   slope=np.angle(np.sum(np.conj(y[:-1000])*0+0j)) if False else np.angle(np.dot((y*win)[5000:],(y*win)[:5000].conj()))/5000
   for _ in range(3):
    b=y*np.exp(-1j*t*slope)*win
    slope+=np.angle(np.conj(b[:5000].sum())*b[5000:].sum())/2973
   return weight+slope,abs(b.sum())
  p1,v=freq(w);p2,u=freq(-f)
  trace.append([start+5000,u/v,p1-p2,p1,v,u])
 data=np.array(trace)
 np.savetxt(p.stem+'.txt',data)
 for l,h in [(50000,300000),(100000,350000),(300000,500000)]:
  t,a,b,c,v,u=data[(data[:,0]>l)&(data[:,0]<h)].T
  k,d=np.polyfit(t,np.log(a),1)
  print(l,h,'gamma %.8g freq %.8f carrier %.8f R² %.8f ratio %.7g→%.7g'%(k,b.mean(),c.mean(),1-np.var(np.log(a)-k*t)/np.var(np.log(a)),a[0],a[-1]))
