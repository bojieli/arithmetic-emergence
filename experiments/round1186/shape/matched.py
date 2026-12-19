from predict import *
import subprocess
rows=[]
for K in [1,2]:
 for name,w in [('lowvol',W*g**(1/3)),('lowcurv',W*np.sqrt(3/(2+1/g**2)))]:
  a=subprocess.check_output(['./radial',str(K),str(w),str(1/np.sqrt(g))])
  x=np.frombuffer(a,dtype=float).reshape(8001,10);assert np.isfinite(x).all()
  z=x[:,5*K-5]+1j*x[:,5*K-4]
  np.save(f'{K}-{name}.npy',z)
  row=estimate_rates(K,name,surrogate(K,name))
  print(row,flush=True);rows.append(row)
write('matched',rows)
