from pathlib import Path
import numpy as np
source=Path('run.py').read_text().split('def obs')[0]
for n in [3,5,7,9]:
 for twist in [True,False]:
  s=source.replace('(10,5,4,5)',str((n,n,2,n))).replace('(Y+j)%5','(Y+j)%'+str(n)).replace('(Z+j*X)%5','(Z+j*X)%'+str(n) if twist else 'Z')
  exec(s)
  out=[]
  for seed in range(12):
   rng=np.random.default_rng(100+seed)
   a0,a1=rng.normal(size=(2,n*n*2,1))
   phase=np.arange(n)*2*np.pi/n
   field=(a0*np.cos(phase)+a1*np.sin(phase)).ravel()
   torques=[]
   field=field/max(abs(field))
   for amp in [.2,.1,.05,.025]:
    q=amp*field;c,f=force(q)
    t=np.tanh(q[:,None]*(x+1)*.5)
    Q=(np.exp(-t-.5*t*t)@b)*.5*q
    def spec(y):return np.fft.fft(y.reshape(-1,n),axis=1)[:,1:n//2+1]/n
    torque=-2*(spec(Q)*spec(c*f).conj()).imag.mean(0)@np.arange(1,n//2+1)
    torques.append(torque)
   out.append(torques)
  med=np.median(np.abs(out),axis=0)
  print(n,twist,med,np.log2(med[:-1]/med[1:]))
