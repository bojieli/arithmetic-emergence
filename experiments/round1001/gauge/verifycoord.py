from coordinit import coordfork as fork
from axial import *
for n in cfg:
 name,h,idx=cfg[n]
 file=Path(f'../../round{n}/{name}/init.py')
 def data(src):
  src=src.replace('"walk.npz"',f'"../../round{n}/{name}/walk.npz"').replace('    def blocks():','    nr=1\n    def blocks():')
  env={'__name__':'validate'};exec(src,env)
  _,nz,_,_,blocks=env['prepare']('plus','p200',h,2,720)
  return np.concatenate([b[:,:,0] for b in blocks],axis=1)
 a=data(file.read_text());b=data(fork(file))
 z=np.arange(-a.shape[-1]//2+1,a.shape[-1]//2+1)*h+100
 assert np.array_equal(a[:,:,abs(z)>97],b[:,:,abs(z)>97])
 v=center(b[0].T[abs(z)<=100],z[abs(z)<=100],h)
 print(n,'weighted k2 center, slope, odd power fraction',v,'max body change',abs(a-b).max(),'max incident diff',abs(a-b)[:,:,abs(z)>97].max())
 for T in [0,40,180,360,720]:
  D=launch(n,T=T,support=64)[3]
  Dref=launch(n,support=64)[3]
  delta=D-Dref
  box=np.sqrt(np.mean(delta[len(D)//2]**2))
  print(n,T,'box RMS diff, local gauge max diff',box,abs(delta-delta.mean(0)).max())
