from pathlib import Path
import numpy as np,sys,subprocess
q=sys.argv[1]
sys.argv=['',q,'loaded','.04']
src=Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0]
if q=='414':
 src=src.replace(".split('q=subprocess')",""".replace("(96-r*c)/16","(200-r*c)/32").split('q=subprocess')""").replace('r>=155','r>=300').replace("tag=dict(l='weak',m='mixed',p='pure')[q]","tag='new414'")
src=src.replace("'2184'","'3584'").replace("L==2817","L==8429").replace("2710-r","4060-r")
exec(src.replace("tag,'1'","tag,'.5'"))
assert h==.5
def calculate(g,extra=0):
 d=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T+extra)],input=idx.astype('i').tobytes()+g.tobytes())
 x=np.frombuffer(d,'d').reshape(-1,65)
 assert np.isfinite(x).all()
 return x[:,cl]
iso=calculate(f,16)
sys.path.insert(0,'../../round1031/tangent')
from calibrate import record

def pulse(t,w):
 x=np.clip(t/w,0,1)*np.pi
 return np.stack([w/np.pi*(10*x-7.5*np.sin(2*x)+1.5*np.sin(4*x)-np.sin(6*x)/6)/32,np.sin(x)**6])
for width in [2880]:
 wave=pulse(r-1820+width/2,width)-width/520*pulse(r-3630,520)
 assert np.max(abs(wave[:,r<380]))<1e-14
 assert abs(wave[0,-1])<1e-10
 wave*=360/width
 target=wave[1,:2*T+1:2]*.0031655
 wave[:,1:]/=2*r[1:]
 for sign in [1,-1]:
  g=f+sign*.0031655*wave[:,None]
  x=calculate(g)
  y,H,r0=record(iso,x,sign*target,np.arange(T+1))
  assert np.all(np.diff(y+.046*H[:,2])>0)
  np.savez_compressed(f'{q}_{width}_{sign}.npz',e=np.column_stack([r0,r0+.046*H[:,2]]),y=y,b=target)
  print(q,width,sign,flush=True)
