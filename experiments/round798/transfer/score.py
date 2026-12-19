import sys
sys.path.insert(0,'../../round793/phase')
sys.path.insert(0,'../../round796/causal')
from estimators import *
from run import read
for law,u,ac in [('tour',.73251581737,.739785923),('balanced',.71477464589,c)]:
 errors=[]
 for tag in ['mixed','pure']:
  def record(m):
   f=Path(tag)/f'{law}_{m}_.04_1_240.txt'
   z=evaluate(f,[.23,.55],96)
   a=np.loadtxt(f.with_suffix('.log'),usecols=(4,))
   assert len(a)==2
   p=read(str(f),24)[0]
   return z,a[1]/a[0],np.polyfit(np.arange(40,201),p[40:201],1)[0]
  try:r,retain,rw=record('0')
  except FileNotFoundError:continue
  print(law,tag,'rest retention',retain)
  for m in ['.15','.30','.42','.50']:
   try:b,retain,bw=record(m)
   except FileNotFoundError:continue
   ratio=b[0,1:4]/r[0,1:4]
   v=b[0,0]
   err=ratio[0]-np.sqrt(1-(v/np.array([u,ac]))**2)
   if m!='.50':errors.append(err)
   print(m,'v block delay raw causal latePositive ball errors W baseline',np.round([v,*ratio,bw/rw,b[2,4],retain,*err],7))
 if len(errors)==6:print(law,'peak errors',np.max(np.abs(errors),axis=0),'passed',np.max(np.abs(errors),axis=0)<.003)
