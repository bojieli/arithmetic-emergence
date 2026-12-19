import os
from pathlib import Path
from score import read,onset,c,R,mu,np
root=Path.cwd()
def rms(x):return np.sqrt(np.mean(x*x))
for law,speeds in [('xy',[.739785922786,.739558782318]),('rotor',[.716661455364,.714278924426]),('tour',[.715473904159,.713625355975]),('uniform',[c,c])]:
 os.chdir(root if law in ['xy','rotor'] else root/'../../round772/angles')
 for h,v in zip(['.04','.02'],speeds):
  for dr in ['1','2']:
   try:t,H,std=read(law,h,dr)
   except FileNotFoundError:continue
   pred=np.sqrt((1-mu**2)/c**2+mu**2/v**2)
   amp=H[t>=390].mean(0)
   ratio=amp/amp[:,3:4]
   print(law,h,dr,'height max relative err',np.max(abs(ratio*c*pred-1)))
   for q in [.1,.5,.9]:
    arr,_=onset(t,H,q)
    assert np.isfinite(arr).all()
    s=np.polyfit(R,arr,1)[0]
    err=s/pred-1
    print(q,'v',np.round(1/s,6),'peak rms iso',np.max(abs(err)),rms(err),rms(s*c-1),'pass',('reference' if law=='uniform' else np.max(abs(err))<.005 and rms(err)<rms(s*c-1)))
