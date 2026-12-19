import numpy as np
from scipy.linalg import expm
from scipy.ndimage import gaussian_filter1d
d=np.loadtxt('demod.txt')
t,w,phase,j,g=d[:,:5].T
drive=d[:,5]+d[:,7]+1j*(d[:,6]+d[:,8])
om=.39460689765802087
q=np.load('s0_1_180_4_0.394613.npz')
x=q['x'][:,4].mean(1);x=x/np.linalg.norm(x)
fr=sum(abs(x)**2*(abs(x/q['r'])/abs(x[0]/q['r'][0]))**2)
delta=q['z'].imag-om
def calc(shift=delta,eta=fr,pump=drive,tracking=True):
 # integrate in phase basis with pair couplings i H2/(2 omega) and its conjugate
 a=np.eye(2,dtype=complex)
 out=[]
 for i,u in enumerate(pump):
  v=1j*u*eta/(2*w[i]);D=1j*shift
  if not tracking:D+=1j*(om-np.gradient(phase,400)[i])
  A=np.array([[D,v],[v.conjugate(),-D]])
  a=expm(400*A)@a
  out.append([abs(a[0,0])+abs(a[0,1]),np.linalg.norm(a[0])])
 return np.array(out)
if __name__=='__main__':
 print('dilution',fr,'shift',delta)
 fine=np.loadtxt('../../round640/full/mixed_1e-05_.05.txt')
 h=np.median(fine[10:41,1])
 for i in range(0,len(w),250):
  sl=slice(i,i+250);zz=drive[sl]
  a=fine[(fine[:,0]>=400*i)&(fine[:,0]<400*(i+250))]
  print('block',int(t[i]-200),'median_pump*1e6 %.4g coherent %.4g maxGrowth*1e6 %.4g Wrel %.4g'%(1e6*np.median(abs(zz)),1e6*abs(zz.mean()),1e6*np.median(abs(zz))*fr/(2*np.median(w[sl])),np.median(a[:,1])/h))
 for evt,kw in [('tracked',{}),('fixed',dict(tracking=False)),('pureGap',dict(shift=-.000385)),('resonant',dict(shift=0)),('coherent',dict(shift=0,pump=abs(drive))),('center',dict(eta=1)),('scramble',dict(pump=drive*np.exp(2j*np.pi*np.random.default_rng(124).random(len(w))))),('noDrive',dict(eta=0))]:
  y=calc(**kw)
  print(evt,'peak %.6g end %.6g RMS %.6g'%(max(y[:,0]),y[-1,0],y[-1,1]))
 scan=np.arange(-60,61,2)*1e-6
 gain=np.array([calc(shift=f)[-1,0] for f in scan])
 print('scan max',scan[np.argmax(gain)],max(gain))
 np.savetxt('scan.txt',np.c_[scan,gain])
