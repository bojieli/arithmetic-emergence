from pathlib import Path
import subprocess as sp
import sys,numpy as np
sys.path.insert(0,"../../round1003/screen")
r=998;tag='arithreturn';T=960;d=25;rad=1430
src=Path('init.py').read_text()
assert 'centers=[]' in src
src=src.replace('if tag==\'-\' or side:continue','if True:continue').replace('"walk.npz"',f'"../../round{r}/{tag}/walk.npz"').replace('    def blocks():','    nr=1\n    def blocks():').replace("f'screened_{h}_{T}.npy'","'../../round1003/screen/chi.npy'")
scope=dict(__name__='setup_check')
exec(src,scope)
nr,nz,ids,b,blocks=scope['prepare']('plus','p200',1/d,2,T)
j=nz//2-100*d
n=rad*d
p=sp.Popen([sys.executable,'setup.py',str(r),str(T),'1',str(rad)],stdout=sp.PIPE)
assert int.from_bytes(p.stdout.read(4),'little')==n
assert np.array_equal(np.frombuffer(p.stdout.read(2500),'i'),ids.ravel())
m=(2*n+1)*8
maxerr=0
y=np.empty((2,125,2*n+1))
for k,x in enumerate(blocks):
    y[:,5*k:5*k+5]=x[:,:,0,j-n:j+n+1]
for t in range(2):
    for k in range(125):
        raw=np.frombuffer(p.stdout.read(m))
        maxerr=max(maxerr,np.max(abs(raw-y[t,k]*(1 if t==0 else .5/d))))
for k in range(125):
    raw=np.frombuffer(p.stdout.read(m))
    assert np.array_equal(raw,np.roll(b[:,k],nz//2)[j-n:j+n+1])
assert p.wait()==0
print(r,maxerr)
