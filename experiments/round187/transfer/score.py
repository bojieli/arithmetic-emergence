from run import *
import cmath
delta=math.tau/5
levels=[abs(cmath.exp(1j*delta*q)+cmath.exp(.181j))for q in range(5)]
def decide(z):
 q=min(range(5),key=lambda i:abs(z-levels[i]))
 return q if abs(z-levels[q])<.09 else 5
def read(r):
 z=sum(v*.4*cmath.exp(-1j*j*delta) for j,v in enumerate(r[:5]))
 assert abs(z-complex(*r[5:7]))<1e-14
 u=[v-sum(r[:5])/5 for v in r[:5]]
 peak=math.hypot(u[0],(u[0]*math.cos(delta)-u[1])/math.sin(delta))
 return [x/(gain*.032*.01)for x in [abs(z),math.sqrt(.4*sum(v*v for v in u)),peak]]
out=[]
for D,m,jobs,raw in map(json.loads,gzip.open('data.gz')):
 for mode in (['early','interp','late']if D==4 else ['late']):
  results=[]
  for job,r in zip(jobs,raw,strict=True):
   assert len(r)==18
   a,b,c,d,q=job[:5]
   want=q*(a*b-c*d)%5 if m in [-1,15]else 5
   f={'early':0,'interp':.5,'late':1}[mode]
   vals=read([(1-f)*x+f*y for x,y in zip(r[:7],r[7:14])])
   results.append([want,vals,[decide(x)for x in vals],[.09-abs(x-levels[want])if want<5 else min(abs(x-l)for l in levels)-.09 for x in vals]])
  assert len(results)==625
  print(D,m,mode,'right',*[sum(t[2][j]==t[0]for t in results) for j in range(3)],'min margin',*[round(min(t[3][j]for t in results),6)for j in range(3)])
  out.append([D,m,mode,results])
assert len(out)==12
Path('results.json').write_text(json.dumps(out))
