import numpy as np,glob
for f in sorted(glob.glob('x*.txt')):
 w=float(np.load('sol'+f[1:4]+'.npz')['w'])
 t,e,err,g,c,s=np.loadtxt(f).T
 assert np.isfinite(e).all() and len(t)==801
 phase=np.unwrap(np.angle(c+1j*s))-w*t
 print(f,*['%.9g'%x for x in [e[0],e[-1],e.ptp() if hasattr(e,'ptp') else np.ptp(e),max(g),err[-1],phase[-1],max(abs(np.sqrt(c*c+s*s)-1))]])
