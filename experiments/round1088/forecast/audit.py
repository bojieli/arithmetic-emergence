import os,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
os.chdir(root/'../../round1079/scan')
sys.path.insert(0,os.getcwd())
from score import read,proj,moving,refpath,cap
base=Path('../../round1080/forecast')
old={(k[0],int(k[1])):np.array(k[2:],float) for line in (base/'measured12.log').read_text().splitlines()[1:-1] if (k:=line.split())}
assert len(old)==12
def rms(x):return np.mean(np.square(x))**.5
def clock(q,d):
 a=read(refpath(q,.02))[0]
 z=read(moving(q,d,.02))[0]
 return proj(a,z)
def second(z):return (z[880:].mean(0)-z[450])@[1,.046]
E=[];actual=[];baseline=[]
for q,d in old:
 tag=dict(l='weak',m='mixed',p='pure')[q]
 y=clock(q,d)
 pred=np.load(base/f'{tag}_{d}_1.npz')['z'][:,:2]
 e=pred-y
 c=e@[1,.046]
 s=c[880:]-c[450]
 assert np.max(abs(np.array([c[880:].mean(),c[450],s.mean()])-old[q,d][[4,7,8]]))<2e-6
 E.append(e);actual.append(second(y)-cap(d)/2)
 baseline.append(second(clock(q,120))-cap(120)/2)
 print(q,d,'trip rms, first, late, second mean, late second RMS, second RMS, peak, time',*np.round([rms(c[200:]),c[450],c[880:].mean(),s.mean(),rms(s),rms(c[450:]-c[450]),max(abs(c[200:])),np.argmax(abs(c[200:]))+200],5))
E=np.array(E)
for name,c in [('projected',E[:,:,0]),('correction',.046*E[:,:,1]),('combined',E@[1,.046])]:
 h=c[:,450,None];s=c[:,450:]-h;late=c[:,880:];sl=late-h
 print(name,'rms trip, first, late mean, second mean, late individual, second individual, second peak',*np.round([rms(c[:,200:]),rms(h),rms(late.mean(1)),rms(sl.mean(1)),rms(sl),rms(s),abs(s).max()],6))
 for n in [1,15,60,210]:
  diff=c[:,200+n:]-c[:,200:-n]
  print('increments',n,'rms',rms(diff),'max',abs(diff).max())
print('second means vs same species 120, zero, frozen',rms(np.subtract(baseline,actual)),rms(actual),rms(sl.mean(1)))
print('second and first opposite signs',sum((sl.mean(1)*h[:,0])<0))
print('forecast error means across widths by profile, first/second')
for q in 'lmp':
 i=np.array([k[0]==q for k in old])
 print(q,h[i].mean(),sl[i].mean())
np.savez_compressed(root/'errors.npz',errors=E,keys=list(old))
