from pathlib import Path
import numpy as np,sys,subprocess
q=sys.argv[1]
sys.argv=['',q,'loaded','.0625']
src=Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0]
if q=='414':
 src=src.replace(".split('q=subprocess')",""".replace("(96-r*c)/16","(200-r*c)/32").split('q=subprocess')""").replace('r>=155','r>=300').replace("tag=dict(l='weak',m='mixed',p='pure')[q]","tag='new414'")
exec(src)
def pulse(t,w):
 x=np.clip(t/w,0,1)*np.pi
 return np.stack([w/np.pi*(10*x-7.5*np.sin(2*x)+1.5*np.sin(4*x)-np.sin(6*x)/6)/32,np.sin(x)**6])
for width in [720,1440]:
 wave=pulse(r-1100+width/2,width)-width/520*pulse(r-2230,520)
 assert np.max(abs(wave[:,r<380]))<1e-14
 assert abs(wave[0,-1])<1e-10
 wave*=360/width
 target=wave[1,:T+1]*.0031655
 wave[:,1:]/=2*r[1:]
 for sign in [1,-1]:
  g=f+sign*.0031655*wave[:,None]
  d=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
  x=np.frombuffer(d,'d').reshape(-1,65)
  assert np.isfinite(x).all()
  np.savez_compressed(f'{q}_{width}_{sign}.npz',b=sign*target,x=x,cl=cl)
  print(q,width,sign,flush=True)
