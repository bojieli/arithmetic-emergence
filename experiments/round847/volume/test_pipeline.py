"""Check end-to-end archive handling and validation without touching measured files."""
from tempfile import TemporaryDirectory
from pathlib import Path
import os
import numpy as np
import score
from score import U,V,t,predict
from gradient import project
def fixture(dest,old,mode):
    ref=V[:,np.argmax(np.linalg.norm(project(V.T),axis=1))]
    A=project(ref)[0]
    a=(2*A[:,None]*np.exp(-4j*np.pi*np.arange(5)/5)).ravel()
    a/=np.linalg.norm(a.real)
    z=np.arange(-360,361)*.5
    name=f'balanced_{mode}_.02_0_240'
    v=.4435 if mode!='0' else 0.
    freq=.407/predict(v)
    k=freq*v/U**2
    bank=np.lib.format.open_memmap(dest/(name+'.npy'),mode='w+',dtype='f4',shape=(241,125,721))
    for i in t:
        bank[i]=(a[:,None]*np.exp(1j*(i*freq-k*z))).real
    mat=np.zeros((241,148))
    mat[:,0]=t
    for idx,col in enumerate(score.columns.values()):
        mat[:,col]=t*(v+.0003*idx*(v!=0))
    # The upstream .txt represents interpolation of the full precision taps.
    # Use an independent scalar implementation as in reduce.py.
    continuum=(a[None,:]*np.exp(1j*(t[:,None]*freq-k*v*t[:,None]))).real
    for i,c in enumerate(mat[:,1]):
        sel=np.arange(-2,4)+int(np.floor(c/.5))+360
        for j in sel:
            q=z[sel[sel!=j]]
            mat[i,2:127]+=(a*np.exp(1j*(i*freq-k*z[j]))).real*np.prod((c-q)/(z[j]-q))
    print('fixture interpolation versus continuum',mode,np.max(abs(mat[:,2:127]-continuum)))
    np.savetxt(dest/(name+'.txt'),mat)
    np.savetxt(old/(name+'.txt'),mat[:,:136])
def test():
    cwd=Path.cwd()
    # Warm cache with actual calibration before changing directory.
    score.anchor()
    with TemporaryDirectory(dir=cwd) as directory:
        root=Path(directory);old=root/'round844/speed';dest=root/'trial/volume'
        old.mkdir(parents=True);dest.mkdir(parents=True)
        for mode in ['0','.48']:fixture(dest,old,mode)
        original=score.oldpath
        try:
            os.chdir(dest)
            score.oldpath=lambda tag,m:old/f'balanced_{m}_.02_0_240.txt'
            score.main()
            import csv
            rows=list(csv.DictReader(open('spreads.csv')))
            assert len(rows)==48
            assert all(int(z['halved']) for z in rows if z['law']=='fixed')
            print('passed')
        finally:
            score.oldpath=original
            os.chdir(cwd)
if __name__=='__main__':test()
