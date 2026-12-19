import numpy as np,sys,subprocess
from pathlib import Path
from scipy.interpolate import CubicSpline
q="414"
rad=sys.argv[1]
tag='new'+q
fn=Path(tag+'.npz')
if not fn.exists():
 raw=np.load('../../round486/mixed/rawm0.'+q+'_0.5_500.0_4_0.npz')
 r=raw['r'];A=raw['A'].copy();A[:,0]-=1
 cs=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([A[:3][::-1],A]))
 rr=np.arange(20001)*.02
 a=cs(rr);u=np.clip((rr-200)/80,0,1)[:,None,None]
 a[:,3:]*=np.cos(u*np.pi/2)**2
 np.savez_compressed(fn,A=a,w=raw['w'])
sys.argv=['',q,'loaded','.0625']
src=Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0]
if rad=="200":
 src=src.replace(".split('q=subprocess')",""".replace("(96-r*c)/16","(200-r*c)/32").split('q=subprocess')""").replace('r>=155','r>=300')
exec(src.replace("tag=dict(l='weak',m='mixed',p='pure')[q]","tag='new'+q"))
def pulse(t,w):
 x=np.clip((t-240)/w,0,1)*np.pi
 return np.stack([w/np.pi*(10*x-7.5*np.sin(2*x)+1.5*np.sin(4*x)-np.sin(6*x)/6)/32,np.sin(x)**6])
z=np.load('../../round1008/joint/drive.npz')
def calc(g,extra=0):
 d=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T+extra)],input=idx.astype('i').tobytes()+g.tobytes())
 a=np.frombuffer(d,'d').reshape(-1,65)
 assert np.isfinite(a).all()
 return a
q=rad
print('support',r[np.any(abs(f[0]-f[0].mean(0))>1e-12,axis=0)][-1],flush=True)
np.savez_compressed(q+'iso.npz',a=calc(f,16),cl=cl)
for key,wave in [('wide',pulse(r-180,760)-1.25*pulse(r-520,280)-410/560*pulse(r-1950,560)),]:
 target=wave[1,:T+1].copy()*.0031655
 wave[:,1:]/=(2*r[1:])
 for sign in [1,-1]:
  x=calc(f+sign*.0031655*wave[:,None])
  np.savez_compressed(q+key+str(sign)+'.npz',x=x,b=sign*target)
  print(q,key,sign,flush=True)
