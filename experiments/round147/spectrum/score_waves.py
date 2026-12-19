from pathlib import Path
import sys,os
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
from score import *
rows=json.loads((here/'waves.json').read_text())
out=[]
for j,r in rows:
 d,q,a,b,s,l,g,L,ca,f,radius,kind,p=j
 if s==0:continue
 ref=angle(next(t for k,t in rows if k[4]==0 and k[6]==g))
 assert all(x<y for x,y in zip(ref,ref[1:]))
 st=2-2*math.cos(math.tau/5)
 h=.20890894205034952/d**2
 stiff=h*[0,st,2+st,st,2*st,st+2-2*math.cos(2*math.tau/5)][kind]
 for mult in [1,1024]:
  v=[x.copy() for x in r]
  for t in v:
   for i in [11,16,21]:t[i]/=mult
  z=summarize(j,v,ref)
  z.update(stiffness=stiff,floor=mult,peakContrast=max(min(x[11:26:5]) for x in r if 26<=x[0]<=31),refFrames=sum(min(x[14:26:5])>1e-6 for x in r))
  out.append(z)
  if mult==1 and g==.032 or mult==1024 and g==.001:continue
  print(kind,round(p,2),g,mult,'%.3g'%z['peakContrast'],z['refFrames'],*[str((u['label'],u['wrong'],passing(z,'normal',i)))for i,u in enumerate(z['normal'])])
(here/'scores.json').write_text(json.dumps(out))
