from pathlib import Path
import sys,numpy as np,subprocess
q=sys.argv[1]
sys.argv=['',q,'loaded','.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0])
def pulse(t,w):
 x=np.clip((t-240)/w,0,1)*np.pi
 return np.stack([w/np.pi*(10*x-7.5*np.sin(2*x)+1.5*np.sin(4*x)-np.sin(6*x)/6)/32,np.sin(x)**6])
wave=pulse(r,760)-1.25*pulse(r-340,280)-410/560*pulse(r-1950,560)
assert abs(wave[0,-1])<1e-10 and abs(wave[0,1000]-128.125)<1e-10
wave[:,1:]/=(2*r[1:])
out={}
for sign in [1,-1]:
 g=f+sign*.0031655*wave[:,None]
 d=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
 z=np.frombuffer(d,'d').reshape(-1,65)[:,cl]
 assert np.isfinite(z).all()
 out[str(sign)]=z
np.savez_compressed(q+'.npz',**out)
