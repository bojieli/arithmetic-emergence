from fit import *
from concurrent.futures import ThreadPoolExecutor
levels=[abs(cmath.exp(1j*k*math.tau/5)+cmath.exp(.181j))for k in range(5)]
def solve(q):
 data=templates(d+'/predict',q,shifts=[(k/100,k/100)for k in range(-16,17)])
 inp=''.join(' '.join(map(str,x))+'\n'for x,t in data)+traces
 r=sp.check_output([d+'/decode'],input=inp,text=True).splitlines()
 assert len(r)==len(samples)*5
 return [min([list(map(float,row.split()))for row in r[i:i+5]],key=lambda t:t[2])for i in range(0,len(r),5)]
def decode(options,obs):
 if math.hypot(*obs)<1e-12:return None
 q=min(range(3),key=lambda k:options[k][2])
 row=options[q];tick,s,rss=row[:3];X=row[3:19]
 assert len(row)==59
 label=5
 if q and min(X[i]for i in (0,1,8,9))>.2:
  A=math.sqrt(X[0]*X[1]);B=math.sqrt(X[8]*X[9])
  mag=abs(sum(complex(*X[j:j+2])for j in [2,4,6,10,12,14]))
  value=math.sqrt(max(0,2+(mag**2-A*A-B*B)/(A*B)))
  k=min(range(5),key=lambda k:abs(levels[k]-value))
  if abs(levels[k]-value)<.09:label=k
 return [q,tick,s,label,[r[2]for r in options],[x*.00032 for x in row[19:]]]
samples=[json.loads(row)[:265]for row in gzip.open('inputs.gz')]
traces=''.join(' '.join(str(v/.00032)for v in x)+'\n'for x in samples)
assert len(samples)==3650
with tempfile.TemporaryDirectory()as d:
 for name in ['predict','decode']:
  sp.run(['c++','-O3','-std=c++17',name+'.cpp','-o',d+'/'+name],check=True)
 with ThreadPoolExecutor(3)as pool:
  result=list(pool.map(solve,range(3)))
Path('predictions.json').write_text(json.dumps([decode(opt,obs)for opt,obs in zip(zip(*result),samples)]))
