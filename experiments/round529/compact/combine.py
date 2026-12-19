from run import profiles,name
from pathlib import Path
import numpy as np
def norm(y):return np.sqrt(np.mean(abs(y)**2))
def get(k,j):
 a=np.load(Path('data')/('w_'+name(('b',220,j,k,2,.05,1100))))
 return a['boost_64_2']/a['boost_64_0']
for k in ('reverse','mirror'):
 try:y=np.array([get(k,j) for j in (0,1,2,-2,-1)])
 except FileNotFoundError:continue
 tag=('mirror',5) if k=='mirror' else ('pred',4)
 z=np.load(f'../tide/{tag[0]}_220_{profiles["b"][1]:.6f}_{tag[1]}_2_0.05.npz')['z'][400:1081]
 pred=z[:,:,1]/z[:,:,0];err=y-pred
 Y=np.fft.fft(err,axis=0)/5
 print('configuration',k)
 for q in [slice(2),2]:
    power=(abs(Y[:,:,q])**2).reshape(5,-1).sum(axis=1)
    print('r',q,'shape err j0, after average, per-j aggregate',norm(err[0,:,q])/norm(pred[:,q]),norm(Y[0,:,q])/norm(pred[:,q]),norm(err[:,:,q])/norm(pred[:,q]))
    print('relative power per shift harmonic',power/power.sum())
    try:cut=get('rad' if k=='reverse' else 'cut',0)
    except FileNotFoundError:continue
    print('error j0 cut',norm((cut-pred)[:,q])/norm(pred[:,q]),'effect relative to uncut',norm((cut-y[0])[:,q])/norm(err[0,:,q]))
