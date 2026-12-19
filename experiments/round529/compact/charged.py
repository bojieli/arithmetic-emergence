from pathlib import Path
import numpy as np
from run import name
def rms(x):return np.sqrt(np.mean(abs(x)**2))
for k,f in [('mirror','full'),('cut','taper')]:
 obs=[];pred=[]
 for j in (0,1,2,-2,-1):
    path=Path('data')/('w_'+name(('b',220,j,k,2,.05,1100)))
    if not path.exists():continue
    a=np.load(path)
    p=np.load(f'../tide/{f}_102_{j%5}.npz')['s'][a['t']]
    y=a['boost_64_2']/a['boost_64_0']
    z=p[:,:,1]/p[:,:,0]
    obs.append(y);pred.append(z)
    print(k,j,'main r20,40 and r60',rms(y[:,:2]-z[:,:2])/rms(z[:,:2]),rms(y[:,2]-z[:,2])/rms(z[:,2]))
 if len(obs)==5:
    y,z=np.array(obs),np.array(pred)
    print('held out j!=0 RMS',rms(y[1:,:,:2]-z[1:,:,:2])/rms(z[1:,:,:2]))
    m,n=np.fft.fft(y,axis=0)[2],np.fft.fft(z,axis=0)[2]
    print('shift 2 per radius',*[rms(m[:,i]-n[:,i])/rms(m[:,i]) for i in range(3)])
