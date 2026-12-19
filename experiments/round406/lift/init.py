import numpy as np
for label in ['1.0','1.2']:
 d=np.load('sol'+label+'.npz')
 for h in [.5,.25]:
  r=h*np.arange(int(1100/h)+2)
  def interp(s):return np.array([np.interp(r,d['r'],a) for a in d[s]]).T[:,:,None]
  Y=interp('Y');u=interp('u')
  Y[r>300]=1-d['E']/(4*np.pi*r[r>300,None,None])
  z=np.arange(5)*4*np.pi/5
  for eps in [0,.001]:
   q=Y-1+np.sqrt(2)*u*(np.cos(z)+eps*np.cos(z/2))
   p=np.sqrt(2)*u*d['w']*np.sin(z)
   np.r_[d['w'],d['E'],q.ravel(),p.ravel()].tofile(f'init{label}_{h}_{eps}.bin')
