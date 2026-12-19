import sys
sys.path.insert(0,'../../round649/formation')
from run import *
r=np.arange(801)
Y=coeff@A
Y/=np.linalg.norm(Y)/np.sqrt(125)
e=np.exp(-.5*(r/70)**2)
for name,f in [('stand',0),('quarter',.25),('half',.5),('threeq',.75),('almost',.95),('reverse',-1),('control',1)]:
 x=Y.real[:,None]*e
 v=m*f*Y.imag[:,None]*e
 def energy(a):
  b=x*a*(2+x*a)
  d=4*np.pi*r*r*(.5*a*a*(v**2+(x*r/70**2)**2)+b*(M@b)/8).mean(0)
  return (4*d[1::2].sum()+2*d[2:-1:2].sum())/3-14
 a=brentq(energy,.000001,.2)
 X=np.stack([x,v])*a
 X+=1e-5*np.random.default_rng(649).normal(size=(2,125,1))*np.array([1.,.4])[:,None,None]*np.exp(-r*r/288)
 with open(name+'_1e-05.bin','wb') as fp:
  idx.tofile(fp);w.tofile(fp);(X*r).tofile(fp)
assert Path('control_1e-05.bin').read_bytes()==Path('../../round649/formation/gaussian_1e-05.bin').read_bytes()
