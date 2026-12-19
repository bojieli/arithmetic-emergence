from pathlib import Path
s=Path('alias.py').read_text().replace("[(2400,180),(4800,360)]","[(2400,480),(4800,720)]")
s=s.replace('[(k,1),(k+2*np.pi,-1)]','[(k,1),(k+2*np.pi,-2),(k+4*np.pi,1)]')
s=s.replace('(.5*weights','(.5*weights').replace('(np.pi*j0(np.pi*r))**2','(2*np.pi*j1(2*np.pi*r)-4*np.pi*j1(4*np.pi*r))**2')
s=s[:s.index('  err=max')]+'''
  f0=f1=0
  for h,g in [(0,1),(2*np.pi,-2),(4*np.pi,1)]:
   f0=f0+g*np.cos(phase+t[i:i+50,None]*h)@w
   f1=f1-g*np.sin(phase+t[i:i+50,None]*h)@(w*(k+h))
  err=max(err,max(abs(f0)),max(abs(f1)))
 print('axis combined residual',err,'standing',max(abs(-2*np.pi*np.sin(2*np.pi*t)+4*np.pi*np.sin(4*np.pi*t))))
 assert e[0]>0 and max(e[1:]/e[0])<.01
'''
exec(s)
