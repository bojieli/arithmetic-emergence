from run import *
from pathlib import Path
from statistics import median
xs=[json.loads(line)for line in gzip.open('data.gz')]
assert len(xs)==25
out=[]
for a,b,seed,m,g,start,branches in xs:
 r=start[34][9:18];V,A,B=[complex(*r[i:i+2]) for i in [2,4,6]]
 t=-4*cmath.phase(V*A*B.conjugate())
 assert [w for w,R in branches]==driver(r)
 k=(a+2)%5-2
 for ch in (0,1):
  pair=[]
  for u,(w,R)in zip([t+.2,t-.2],branches[:2]):
   row=R[39]
   obs=read(row,1,ch)
   pred=sum(gains[ch][j]*w[j]*math.cos(k*(j*math.tau/5-u)) for j in range(5))
   error=math.remainder(obs[4]*math.pi/5-k*u,math.pi)
   pair.append(dict(u=u,pred=pred,obs=obs,error=error,passed=obs[0]!=5 and abs(error)<=.05))
  out.append([a,b,ch,pair,math.remainder(pair[0]['error']-pair[1]['error'],math.pi)])
for ch in (0,1):
 s=[r for r in out if r[2]==ch];z=[v for r in s for v in r[3]];e=[abs(v['error'])for v in z]
 print('channel',ch,'pass,blank,median,worst,delta errors >.05',sum(v['passed']for v in z),sum(v['obs'][0]==5 for v in z),median(e),max(e),sum(abs(r[4])>.05 for r in s))
print('joint',sum(all(r[3][j]['passed']for r in out[i:i+2])for i in range(0,50,2)for j in (0,1)))
Path('results.json').write_text(json.dumps(out))
