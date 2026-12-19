from scipy.interpolate import CubicSpline
from analyze import *
def test(z,tag):
 T=len(z['R'])-1
 t=np.arange(T+1)
 a=z['A'].reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 u=z['Y'].reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 f=z['R']
 power=z['power']
 dp=np.sum((a.conj()*u).real,1)/power
 # phase lag from the instantaneous vector vs integrated parallel transport
 dq=np.sum((a.conj()*u).imag,1)/power**2
 raw=dq*1e6*CubicSpline(z['phase'],t)(z['phase'],1)
 def regress(t,v,p):
  s=2*np.pi*t/p
  X=np.array([np.ones(len(t)),t-t.mean(),np.sin(s),np.cos(s)]).T
  w=np.linalg.lstsq(X,v,rcond=None)[0]
  return w,rms(v-X@w)
 tr=t[540:4321];te=t[4320:];all_t=t[540:]
 p=fit(savgol_filter(power,81,2)[tr],tr)[0]
 w,e=regress(tr,f[tr],p)
 y=2*np.pi*te/p
 pred=w[0]+w[1]*(te-tr.mean())+w[2]*np.sin(y)+w[3]*np.cos(y)
 plain=np.polyfit(tr,f[tr],1)
 print(tag,'baseline period',round(p,2),'test/full training slope',round(slope(f[te],te),3),round(w[1],3),'forward RMS vs trend only',round(rms(pred-f[te]),2),round(rms(np.polyval(plain,te)-f[te]),2))
 for name,v in [('integrated',f),('instant',raw),('difference',f-raw),('power',power),('tangent power',dp)]:
  w,e=regress(all_t,v[all_t],p)
  print(name,'drift amplitude rmsrel angle',*np.round([w[1],np.linalg.norm(w[2:]),e/np.std(v[all_t]),np.arctan2(w[3],w[2])],6))
 print('late sign change count',np.sum(np.diff(np.sign([slope(f[i:i+181],np.arange(181)) for i in range(540,T-179,180)]))!=0))
for s in ['fold_*_2.0_0.125_8640_10000_145','fold_*_2.0_0.0625_8640_10000_145','fold_*_2.0_0.125_8640_540_145']:
 if not all(Path(s.replace('*',i)+'.npz').exists() for i in tags):continue
 print(s)
 for tag,z in zip(tags,load(s)):test(z,tag)
