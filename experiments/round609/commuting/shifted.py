from prepare import *
import equilibrium as E
def matrix(mode=1):
 src=Path('../../round600/abelian/bands.py').read_text().split('def make(nw):')[1].split('def kernels')[0]
 src=src.replace('return sorted(band)[a*pow(int(c),-1,5)%5]+freq[d]','''i=a*pow(int(c),-1,5)%5
  if c in [1,4] and i in [0,mode]:i=mode-i
  return sorted(band)[i]+freq[d]''')
 from bands import graph
 m=dict(globals(),mode=mode,graph=graph)
 exec('def create(nw):'+src,m)
 return m['create'](1)[1]
if __name__=='__main__':
 C=matrix()
 V=C.reshape(5,25,5,25)
 A=np.fft.ifft(V[0],axis=1)*5
 np.stack([A.real,A.imag]).astype('d').tofile('Cs.bin')
 np.save('Cswap.npy',C)
 E.b=sorted(h1)[1];M.cache_clear()
 for label in ['mixed','pure','weak']:
  r,X,w,Q=base(label)
  Y,t,it=solve(X,r,w,1,Q)
  print(label,'omega',t,'ppm',1e6*(t/w-1),'Q',Q,flush=True)
  name=label+'_swap_4_500.npz'
  np.savez_compressed(name,A=Y,r=r,w=t,Q=Q)
  export(name)
  prepare(label,'swap')
 s=Path('seeded.cpp').read_text().replace('mixed_uniform.bin','mixed_swap.bin').replace('b=.12919400135707854','b='+str(E.b))
 Path('swaprun.cpp').write_text(s)
 s=Path('tangent.cpp').read_text().replace('C.bin','Cs.bin')
 Path('swaptan.cpp').write_text(s)
