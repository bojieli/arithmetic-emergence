from run import *
from read import read
from pathlib import Path
from statistics import median
def evaluate(x):
 a,b,seed,mask,g,start,branches=x
 assert len(start)==86 and [v for v,r in branches]==driver(start[34][9:18])
 assert all(len(r)==56 and abs(r[39][0]-38.4)<1.e-8 for v,r in branches)
 q=a*b%5
 def proj(r,ch):
  z,A,B=[complex(*r[i:i+2]) for i in [18+ch*2,22,24]]
  return z*A*B.conjugate()/abs(A*B)
 out=[]
 for ch in range(2):
  rows=[r[39] for v,r in branches]
  obs=[read(r,1,ch)for r in rows]
  z=proj(rows[2],ch)/proj(rows[3],ch)
  pred=.4*((a+2)%5-2)
  out.append(dict(first=read(start[34],0,ch)[0]==q,correct=[obs[i][0]==a*(q+i)%5 for i in range(2)],silent=obs[4][0]==5,obs=obs,pred=pred,angle=cmath.phase(z),error=math.remainder(cmath.phase(z)-pred,math.tau),ratio=abs(z)))
 return dict(a=a,b=b,delta=math.remainder(branches[0][0]-q*math.tau/5,math.tau),results=out,minimum=min([min(start[j][5:7])for j in (34,43)]+[min(rows[j][5:7])for v,rows in branches for j in (39,48)]))
xs=[evaluate(json.loads(row))for row in gzip.open('data.gz')]
assert [(x['a'],x['b'])for x in xs]==cases
print('enclosure',min(x['minimum'] for x in xs),'max input phase error',max(abs(x['delta'])for x in xs))
for ch in (0,1):
 ys=[x['results'][ch]for x in xs];errors=[abs(y['error'])for y in ys]
 print('channel',ch,'first,active,silent',sum(y['first']for y in ys),sum(sum(y['correct']) for y in ys),sum(y['silent'] for y in ys))
 print('dither blank',sum(r[0]==5 for y in ys for r in y['obs'][2:4]),'error >.05',sum(e>.05 for e in errors),'median max',median(errors),max(errors),'max amplitude ratio deviation',max(abs(1-y['ratio'])for y in ys))
 for i in range(0,25,5):print(i//5,ys[i]['pred'],*[round(y['angle'],5)for y in ys[i:i+5]])
Path('results.json').write_text(json.dumps(xs))
