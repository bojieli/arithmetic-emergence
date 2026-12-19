from pathlib import Path
import sys,os
base=Path(__file__).resolve().parents[2]
os.chdir(base/'round1174/prediction')
sys.path.insert(0,'.')
from controller import *
o=h*np.floor(t/np.sqrt(5)/h+.5)
for r in sys.argv[1:]:
 tags=[r+'-axial',r+'-heavy']
 qs=[np.load('../../round1166/shared/'+n+'.npz')['q'] for n in tags]
 E=np.mean([np.load('../../round1169/observer/'+n+'.npz')['e'] for n in tags],axis=0)
 x,s=path(qs,o,E)
 for name,z in [('straight',t/np.sqrt(5)),('shared',x)]:
  for tag,q in zip(tags,qs):
   a=sample(q,z,o)[:-14]
   mag=np.abs(a)/abs(a[0])
   bad=np.flatnonzero((mag<=.05)&(np.arange(len(a))>=2000))
   inc=-np.angle(a[1:]*a[:-1].conj())
   print(tag,name,'min',min(mag[2000:]),'at',np.argmin(mag[2000:])+2000,'failures',len(bad),'first last',bad[:1],bad[-1:],'reversals',int((inc<=0).sum()),'mean v',z[-1]/8000)
