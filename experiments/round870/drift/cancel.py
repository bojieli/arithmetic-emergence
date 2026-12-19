from harmonic import *
def at(s,dt):
 if s=='middle':return load('mixed',dt)
 p=Path(f'{s}_mixed_2.0_{dt}_8640_10000_145.npz')
 q=np.load(p)
 x=q['A'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 y=q['Y'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 ref=x[0]/np.linalg.norm(x[0])
 r=q['power'];dr=np.sum((x.conj()*y).real,1)/r
 ph=q['phase'];dph=q['R']*1e-6/CubicSpline(ph,t)(ph,1)
 return (x@ref.conj(),r,ph),(y@ref.conj(),dr,dph)
def score(dt,weights=None):
 vars=[]
 for s in ['early','middle','late']:
  ref,var=at(s,dt)
  vars.append(var)
 p=704.
 def measure(var,l,h):
  q=harm(ref,var,p,l,h)
  return np.array([q[1],q[2],q[5],spectral(ref,var,p,l,h)[0][2],q[0]])
 x=np.array([measure(v,800,4320) for v in vars])
 if weights is None:
  weights=np.cross(x[:,0],x[:,1]);weights/=np.max(abs(weights))
 combined=[np.einsum('i,ij->j',weights,v) for v in zip(*vars)]
 print('dt',dt,'weights',weights)
 for l,h in [(800,4320),(4320,8640),(800,8640),(1600,8100)]:
  z=np.array([measure(v,l,h) for v in [*vars,combined]])
  print(l,h,'dGain dPhase age amplitude carrier drift harmonic drift')
  print(np.round(z,6))
  print('ratios envelope age carrier',np.linalg.norm(z[-1,:2])/np.max(np.linalg.norm(z[:3,:2],axis=1)),z[-1,2]/np.max(z[:3,2]),abs(z[-1,3])/np.max(abs(z[:3,3])))
 return weights
if __name__=='__main__':
 w=score(.125)
 np.savetxt('weights.txt',w)
 if Path('late_mixed_2.0_0.0625_8640_10000_145.npz').exists() and Path('early_mixed_2.0_0.0625_8640_10000_145.npz').exists():score(.0625,w)
