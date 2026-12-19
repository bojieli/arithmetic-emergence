from run import *
import math,cmath
from collections import Counter
delta=math.tau/5
D=[json.loads(gzip.decompress(Path(f'data{k:02d}.gz').read_bytes()))[1]for k in range(len(jobs))]
def I(x,i):return complex(x[i],x[i+1])
def label(z):return 3*round(cmath.phase(z*z)/delta)%5
def answer(x,i,ref=False):
 if x[i+2]<1e-6 or abs(I(x,i))<=x[i+2]*1e-12:return 5
 if ref:return 3*round(x[i+3]/delta)%5 if x[i+4]>1e-6 else 5
 return label(I(x,i))
def events(R,off=10,ref=False):
 single=[[answer(x,i,ref)for i in (off,off+5,off+10)]for x in R]
 one=[y[0]if len(set(y))==1 else 5 for y in single]
 triple=[z if t>=2 and z==one[t-2]==one[t-1]else 5 for t,z in enumerate(one)]
 return single,one,triple
def report(r,w,off=10,ref=False):
 single,one,triple=events(r,off,ref)
 def score(s):
  return (sum(k!=5 for k in s),sum(k!=5 and k!=w for k in s))
 def rows(a,b):
  u=[(t,x)for t,x in enumerate(triple)if a<=t<b and x!=5]
  return [*score([k for x in single[a:b]for k in x]),*score(one[a:b]),*score(triple[a:b]),u[0]if u else None,u[-1]if u else None,max(min(abs(I(x,i))/x[i+2]for i in range(off,off+15,5))for x in r[a:b])]
 return [rows(0,260),rows(260,341),rows(341,501)]
allres=[]
for k,(j,r)in enumerate(zip(jobs,D)):
 a,b,g,L,amp,p=j;w=2*b%5 if g and min(a,b)>=0 else 5
 res=dict(job=j,center=report(r,w),ref=report(r,w,ref=True),origin=report(r,w,25),drift=max(abs(x[2]/r[0][2]-1)for x in r),max_v=max(abs(x[4]-y[4])/.1 for x,y in zip(r,r[1:])))
 print(k,*res['center'],res['ref'][1][6],res['origin'][1][6])
 allres.append(res)
def bilateral(k,t,i):
 return I(D[k][t],i)-I(D[0][t],i)-I(D[6+k][t],i)+I(D[6][t],i)
for k in range(1,6):
 res=allres[k]
 hits=events(D[k],25)[2]
 r=[]
 for t in range(260,501):
  for i in (25,30,35):
   x=D[k][t];v=I(x,i);m=x[i+2];z=bilateral(k,t,i)
   r.append([t,i,abs(v)/m,abs(z)/m,abs(z-v)/m,abs(z-v)/abs(v),label(z),label(v),hits[t]])
 res['bilateral']=r
 for a,b in [(260,340),(341,500)]:
  y=[q for q in r if a<=q[0]<=b]
  ok=[q for q in y if q[-1]!=5]
  print('bilateral',k,a,'count',len(ok),'peak',max(q[3]for q in y),'background',max(q[4]for q in y),'relative',max((q[5]for q in ok),default=0),'labels',Counter(q[6]for q in ok))
for t1,t2 in [(260,341),(341,501)]:
 for pair in [(3,16),(6,17)]:
  print('box',pair,t1,max(abs(I(x,i)-I(y,i))/x[i+2]for x,y in zip(*(D[k][t1:t2]for k in pair))for i in range(25,40,5)),max(abs(x[4]-y[4])for x,y in zip(*(D[k][t1:t2]for k in pair))))
 for k in (3,13,14,15):
  print('test',k,t1,max(min(abs(I(x,i))/x[i+2]for i in range(25,40,5))for x in D[k][t1:t2]))
Path('results.json').write_text(json.dumps(allres))
