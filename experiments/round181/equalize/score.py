from run import *
from pathlib import Path
from statistics import median
xs=[json.loads(line)for line in gzip.open('data.gz')]
assert len(xs)==25
out=[]
for a,b,seed,m,g,start,branches in xs:
 assert [w for w,r in branches]==driver(start[34][9:18])
 for w,r in branches[:-1]:assert abs(math.hypot(*w)-1)<1e-12
 for ch in (0,1):
  for opt in (0,1,2):
   r,s=[branches[i][1][39]for i in (2*opt,2*opt+1)]
   def wave(y):return complex(*y[18+2*ch:20+2*ch])
   pred=.4*((a+2)%5-2)
   u,v=[read(y,1,ch)for y in (r,s)]
   raw=cmath.phase(wave(r)/wave(s))
   err=math.remainder(raw-pred,math.tau)
   local=math.remainder((u[4]-v[4])*math.pi/5-pred,math.pi)
   out.append([a,b,ch,opt,raw,pred,err,local,int(u[0]==5)+int(v[0]==5)])
print('calibration',gains)
for ch in (0,1):
 for opt in (0,1,2):
  group=[x for x in out if x[2:4]==[ch,opt]]
  def stats(i):
   xs=[abs(r[i])for r in group]
   return [median(xs),max(xs),sum(x>.05 for x in xs)]
  print('channel,correction',ch,opt,'median max failures raw,local',stats(6),stats(7),'blank',sum(r[8]for r in group))
Path('results.json').write_text(json.dumps(out))
