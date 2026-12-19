import subprocess,numpy as np
from score import read,c,t,z,CubicSpline
def fetch(host,d,q):
 f=f'uniform_{q}{d}_.04_1080_2'
 cmd=f'cd /public-tools/r902; if test -f {f}.txt; then cat {f}.txt; else cat {f}.tmp; fi'
 b=subprocess.check_output(['mier-connect','ssh','cloudml'+str(host),'--',cmd]).splitlines(keepends=True)
 b=b[:(len(b)-1)//6*6]
 a=np.loadtxt(b).reshape(-1,2,3,10)[:,0]
 assert (a[:,1,0]==np.arange(len(a))).all()
 return a
for d,hm,hw in [(200,5,2),(240,4,5),(300,4,4)]:
 def age(h,q,k):
  a=fetch(h,d,k)[:,1]
  b=read('../../round860/memory','isolated',q,200,1080)
  folder='../../round'+{200:'791/uniform',240:'811/distance',300:'836/forecast'}[d]
  n=min(len(a),721)
  assert abs((a[:n]-read(folder,'uniform',k,d,720)[:n])[:,[3,6]]).max()<1e-5
  return CubicSpline(b[:,6],t,extrapolate=False)(a[:,6])
 a,b=age(hm,'m','mw'),age(hw,'l','ww')
 n=min(len(a),len(b))
 y=1e6*(a[:n]-b[:n])
 r=z['R'][:,list(z['D']).index(d),1,:n]
 x=np.load(f'../../round911/transfer/forecast_mixed_{d}_1.0_0.125.npz')['x'][:,0,:n]
 g=CubicSpline(t[:n],np.vstack(((r[1]-r[0])*1e6-y,(x[0]-x[1])*1e6)).T)
 print(d,'through',n-1)
 for off in [-160,40]:
  u=2*d/c+np.arange(off,off+121)
  if u[-1]>n-1:continue
  m,p=np.polyfit(u,g(u),1)[0]
  print(off,'observed one-way excess, predicted dipole, residual',m,p,m-p)
