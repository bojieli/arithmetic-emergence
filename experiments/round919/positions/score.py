from predict import *
from pathlib import Path
def phase(f):
 a=np.load(str(f)+'.npy')
 b=a.reshape(len(a),2,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 p=np.vstack([np.zeros(2),np.angle((b[:-1].conj()*b[1:]).sum(2)).cumsum(0)])
 y=np.loadtxt(str(f)+'.txt').reshape(len(a),2,3,10)[:,0,1,6]
 assert abs(p[:,1]-y).max()<1e-8
 return p
def delta(q,d):
 r=phase(f'../../round860/memory/isolated_{q}200_.04_1080_2')
 tag='mw' if q=='m' else 'ww'
 y=phase(f'../../round902/roundtrip/uniform_{tag}{d}_.04_1080_2')
 a,b=[CubicSpline(u,np.arange(1081),extrapolate=False)(v[:1073]) for u,v in zip(r.T,y.T)]
 return 1e6*(a-b)
z=[]
for d in [200,240,300]:
 f=predict(d)
 for h in [1.,.5]:
  path=Path(f'path{d}_{h}_0.0625.npz')
  if path.exists():
   a=np.load(path)['x']
   print(d,h,'half dt',slopes((a[0,1:]-a[1,1:]).sum(0)*1e6,d))
 try:v=slopes(delta('m',d)-delta('l',d),d)
 except FileNotFoundError: print(d,'pending');continue
 print(d,'observed',v,'predicted',f,'error',f-v)
 z.append([v[1:],f[1:]-v[1:]])
if len(z)==3:
 a,b=np.mean(np.array(z)**2,axis=(0,2))**.5
 print('RMS zero forecast',a,b,'pass',a>b and (np.array(z)[:,0]*[1,-1]>0).all())
