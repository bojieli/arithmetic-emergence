"""Directional contrast independent of the rest *trajectory*. Approximate clock units via signed mean phase rate."""
import numpy as np,sys
sys.path.insert(0,'../../round957/volume')
from score import demod,c,center
from estimate import mode
def read(root,tag):
    f=root+'/'+tag+'_p200_.04_720_2'
    rec=np.loadtxt(f+'.txt').reshape(721,2,3,10)[:,0,1]
    z=mode(np.load(f+'.npy')[:,1])
    vol=center(np.load(f+'.vol.npy',mmap_mode='r'),36,2)
    return np.column_stack([demod(x/c,rec[:,6])[0]for x in [rec[:,3],vol]]+[rec[:,6],np.unwrap(np.angle(z@z[0].conj()))])
for folder in ('../../round990/offset','.'):
    a,b=[read(folder,k) for k in ('plus','minus')]
    for l,u in [(480,680),(480,580),(580,680)]:
        slope=lambda x:np.polyfit(np.arange(l,u+1),x[l:u+1],1)[0]
        d=slope((a-b)/2)
        avg=slope((a+b)/2)
        print(folder,l,u,'odd velocity, avg velocity, odd direct ppm',d[:2],avg[:2],1e6*d[2:]/avg[2:])
