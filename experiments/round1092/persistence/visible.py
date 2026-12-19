"""Standing vs packet with common nonzero scalar oscillation at every sensor."""
from pathlib import Path
s=Path('aliasboth.py').read_text()
x=Path('alias.py').read_text()
x=x.replace(' e=.5*weights@np.sum(u*u,axis=0)',''' e=.5*weights@np.sum(u*u,axis=0)
 times=np.array([0.,200.,500.,900.])
 f=.4
 q=.01*f*np.stack([j0(f*r)[:,None]*np.sin(f*times),j1(f*r)[:,None]*np.cos(f*times)])
 stand=np.stack([np.zeros_like(r),2*np.pi*j1(2*np.pi*r)-4*np.pi*j1(4*np.pi*r)])[:,:,None]
 en=lambda y:.5*weights@np.sum(y*y,axis=0)
 energy=4000.
 def matched(a):
  u0,v0,w0=en(a)[0],(en(a+q)-en(a)-en(q))[0],en(q)[0]-energy
  scale=(-v0+np.sqrt(v0*v0-4*u0*w0))/(2*u0)
  return scale,en(q+a*scale)/energy
 print(n,m,'visible probe',en(q)/energy,'scaled standing',matched(stand),'scaled packet',matched(u))''')
exec(s.replace("s=Path('alias.py').read_text()", "s=x"))
