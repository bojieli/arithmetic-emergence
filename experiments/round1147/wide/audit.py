"""Validate h=.5 sensor and local energy against raw records on the compute host."""
import hashlib,sys
from pathlib import Path
import numpy as np
for p in Path(sys.argv[1]).read_text().splitlines():
 g,k,T,h,dt,v,*_=p.split()
 f=Path(k+'.bin')
 if not f.exists():continue
 a=np.load('compact/'+k+'.npz')
 m=np.load('compact/'+k+'-modes.npz')['nominal']
 assert float(h)==.5 and float(v) in [0,.5] and int(T)==8000
 np.testing.assert_allclose(a['params'],[8000,.5,float(dt),float(v),1])
 x=np.memmap(f,dtype='<f8',mode='r')
 assert x.size==1+81*321*1441+8001*961*10 and x[0]==a['total']
 q=x[1+81*321*1441:].reshape(8001,961,10)
 assert np.array_equal(q[:,480],m)
 e=x[1:1+81*321*1441].reshape(81,321,1441)
 R,Z=np.mgrid[:321,-720:721]*.5
 d=np.pi*.5*np.maximum(0,np.minimum((R+.25)**2,1.e4-Z*Z)-np.maximum(0,R-.25)**2)
 measured=np.einsum('ijk,jk->i',e,d)
 diff=max(abs(measured-a['energies'][:,1]))
 assert diff<1e-9
 chk=hashlib.sha256()
 with f.open('rb') as inp:
  for block in iter(lambda:inp.read(8<<20),b''):chk.update(block)
 print(k,'sensor exact ',m.shape,'E100 maximum difference',diff,'raw sha256',chk.hexdigest())
