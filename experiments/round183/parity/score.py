from run import *
import statistics as st
from pathlib import Path
def load(path):return [json.loads(line) for line in gzip.open(path+'/data.gz')]
old=load('../../round182/joint');new=load('.')
assert len(old)==len(new)==25
def terms(p,m,h):
 return [(x-y)/(2*h) if i in (18,19,20,21,24,25) else (x+y)/2 for i,(x,y)in enumerate(zip(p,m))]
out=[]
for o,n in zip(old,new):
 assert o[:-1]==n[:-1] and o[-1][-1]==n[-1][-1]
 a,b,seed,m,g,start,branches=n
 r=start[34][9:18];V,A,B=[complex(*r[i:i+2])for i in [2,4,6]]
 t=-4*cmath.phase(V*A*B.conjugate())
 for i,u in enumerate((t+.2,t-.2)):
  p=o[-1][i][1][39];rev,h,mh=[br[1][39]for br in branches[3*i:3*i+3]]
  x=terms(p,rev,1);y=terms(h,mh,.5);z=[(4*j-k)/3 for j,k in zip(y,x)]
  for typ,R in enumerate([p,rev,h,mh,x,y,z]):
   record=[]
   for ch in (0,1):
    obs=read(R,1,ch)
    err=math.remainder(obs[4]*math.pi/5-((a+2)%5-2)*u,math.pi)
    record.append([obs[0],err,obs[0]!=5 and abs(err)<=.05,obs[1:4]])
   out.append([a,b,i,typ,record])
for i,name in enumerate(['positive','negative','half','negative half','odd','half odd','extrapolated']):
 s=[row[-1]for row in out if row[3]==i]
 print(name,'joint',sum(all(r[2]for r in pair)for pair in s))
 for ch in [0,1]:
  v=[r[ch]for r in s]
  print(ch,'correct,blank,median,worst',sum(x[2]for x in v),sum(x[0]==5 for x in v),st.median(abs(x[1])for x in v),max(abs(x[1])for x in v))
Path('results.json').write_text(json.dumps(out))
