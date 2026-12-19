from production import one,c
import numpy as np,os
from pathlib import Path
root=Path.cwd()
for tag in ['weak','mixed','pure']:
 for label,path in [('XY',root/tag),('balanced',root/('../../round744/moving' if tag=='weak' else '../../round748/profiles/'+tag))]:
  if not path.exists():continue
  os.chdir(path)
  for h,u in [('.02',.7395587823),('.04',.7397859228),('.08',.7406825593)]:
   for start in [60,120]:
    try:b=one('tour','boost',h,1,start);r=one('tour','rest',h,1,start)
    except FileNotFoundError:continue
    ratio=b[1]/r[1];v=b[0]*c
    err=ratio-np.sqrt(1-(v/np.array([c,u]))**2)
    ok=abs(b[0]-.5)<.02 and all(abs(a[2]-1)<.1 and abs(a[3]-1)<.1 and a[4]>.95 for a in (r,b))
    print(tag,label,h,start,'beta rms norm ball ratio impliedSpeed',*np.round([b[0],*b[2:5],ratio,v/np.sqrt(1-ratio**2)],7),'errors',err,'gates',bool(ok),abs(err)<.003)
  os.chdir(root)
