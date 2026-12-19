from analyze import *
from scipy.optimize import brentq
def freq(w,h,s):
 x=np.array([1,4,6,9,11,14,16])
 a=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125.
 c=np.exp(np.tanh(s)+np.tanh(s)**2/2)
 v=np.exp(np.tanh(4*np.tanh(s))/2)
 def f(k):
  l=2-2*np.cos(5*k)
  return c*c*((2-2*a@np.cos(k*x))/8+v*(l/25+l*l/300))-(2*np.sin(w*h/2)/h)**2
 return brentq(f,0,.46)
def band(name):
 cfg,a,y,m,A,B=get(name);N,R,h,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 if T/B<100:return
 p=np.fromfile(name+'.bin').reshape(-1,2,10,5)
 t=h*np.arange(len(p))
 z=p[(t>=50*B)&(t<=100*B),1,1:,:].mean(axis=-1).reshape(-1,3,3)
 n=len(z);win=np.hanning(n);win/=np.sqrt(n*(win@win))
 Z=np.fft.fft(win[:,None,None]*z,axis=0);w=-2*np.pi*np.fft.fftfreq(n,h)
 k=(abs(Z[:,:,2])**2).sum(axis=1)
 i=(k*((w>=.04)&(w<=.28))).argmax()
 nm=np.arange(i-2,i+3)
 f=w[i];r=np.linspace(3*R,4*R,101)
 phase=R*freq(f,h,0)
 alpha=m*A/(4*np.pi)
 q=-alpha/r+(0 if seed else alpha/(N/2-16))
 ks=np.array([freq(f,h,s)for s in q]);phi=(ks[1:]+ks[:-1]).mean()*R/2
 inside=Z[nm,:,1]*(3*R);outside=Z[nm,:,2]*(4*R)
 ratio=np.vdot(inside,outside)/np.vdot(inside,inside)
 power=8*np.pi*(abs(outside)**2).sum()/3
 mask=(a[:,0]>=50*B)&(a[:,0]<=100*B)
 loss=np.polyfit(a[mask,0],a[mask,58],1)[0]
 out=dict(name=name,frequency=f,gain=abs(ratio),angle=np.angle(ratio),coh=abs(np.vdot(inside,outside))/(np.linalg.norm(inside)*np.linalg.norm(outside)),phase=phase,pred=phi,separation=2*abs(np.sin(phi)),power=power,loss=loss,share=power/loss)
 for label,th in [('out',phi),('in',-phi),('flat',0),('vac',phase)]:out[label]=np.linalg.norm(inside*np.exp(1j*th)-outside)/np.linalg.norm(outside)
 return out
rows=[band(n) for n in names() if n.startswith('long') and Path(n+'.bin').exists()]
rows=[r for r in rows if r]
if rows:write(rows,'radiation.csv')
for r in rows:print(r['name'],*['%.6g'%r[k]for k in ['frequency','gain','angle','coh','phase','pred','out','in','flat','vac','share']])
