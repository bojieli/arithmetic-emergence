from score import *
from scipy.signal import find_peaks
for name in sys.argv[1:]:
 cfg,a,y,m,A,B=get(name)
 dt=cfg['args'][2]
 u=np.fromfile(name+'.bin').reshape(-1,2,10,5)
 t=np.arange(len(u))*dt
 z=np.fft.fft(u[t>=t[-1]/2,1,:,:],axis=-1)/5
 w=-np.fft.fftfreq(len(z),dt)*2*np.pi
 s=abs(np.fft.fft(np.hanning(len(z))[:,None,None]*z,axis=0))/len(z)*2
 for j in [0,7,9]:
  for k in range(3):
   g=s[:,j,k];ip=find_peaks(g)[0]
   if not k:ip=ip[w[ip]>0]
   ii=ip[np.argsort(-g[ip])[:6]]
   print(j,k,' '.join('%.6f:%.3g'%(w[x],g[x])for x in ii))
