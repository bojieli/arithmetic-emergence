from pathlib import Path
import subprocess as sp
import sys,numpy as np
for r,tag,T,d,rad in [(969,'walk',720,25,1080),(990,'offset',720,25,1080),(985,'finewalk',720,50,1080),(998,'arithreturn',960,25,1430)]:
    src=Path(f'../../round{r}/{tag}/init.py').read_text()
    assert 'centers=[]' in src
    # remove matter only and keep first radial block with minimal memory
    src=src.replace('    for side,tag in enumerate','    for side,tag in enumerate').replace('if tag==\'-\' or side:continue','if True:continue').replace('"walk.npz"',f'"../../round{r}/{tag}/walk.npz"').replace('    def blocks():','    nr=1\n    def blocks():')
    scope=dict(__name__='setup_check')
    exec(src,scope)
    nr,nz,ids,b,blocks=scope['prepare']('plus','p200',1/d,2,T)
    j=nz//2-100*d
    n=rad*d
    path=sp.Popen([sys.executable,'setup.py',str(r),str(T),'1',str(rad)],stdout=sp.PIPE)
    assert int.from_bytes(path.stdout.read(4),'little')==n
    assert np.array_equal(np.frombuffer(path.stdout.read(2500),'i'),ids.ravel())
    m=(2*n+1)*8
    maxerr=0
    y=np.empty((2,125,2*n+1))
    for k,x in enumerate(blocks):
        y[:,5*k:5*k+5]=x[:,:,0,j-n:j+n+1]
    for t in range(2):
        for k in range(125):
            raw=np.frombuffer(path.stdout.read(m))
            maxerr=max(maxerr,np.max(abs(raw-y[t,k]*(1 if t==0 else .5/d))))
    for k in range(125):
        raw=np.frombuffer(path.stdout.read(m))
        assert np.array_equal(raw,np.roll(b[:,k],nz//2)[j-n:j+n+1])
    assert path.wait()==0
    print(r,maxerr)
    del y,b,blocks
