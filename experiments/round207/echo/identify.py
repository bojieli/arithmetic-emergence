from run import *
from reach import *
from collections import defaultdict
with tempfile.TemporaryDirectory()as t:
 exe=t+'/tangent'
 subprocess.run(['c++','-O3','-std=c++17','tangent.cpp','-o',exe],check=True)
 it=iter(subprocess.check_output([exe],input='\n'.join(map(str,periods))+'\n',text=True).splitlines())
 traces={}
 for W in periods:
  a,b,d=[list(map(float,next(it).split()))for _ in range(3)]
  traces[W,0]=a;traces[W,1]=b
  tick,val=tangent(W)
  assert not any(d[:tick]) and abs(d[tick]/val-1)<1e-12
  print('linear',W,tick,d[tick],val)
  assert max(abs(x-y-z)for x,y,z in zip(a,b,d))<1e-13
def decide(obs,candidates,t):
 if not obs[0]:return None,0
 w=[v/obs[0]for v in obs[1:t+1]]
 def loss(x):
  return max(abs(a-b) for a,b in zip(w,traces[x][1:t+1]))
 ranks=sorted((loss(c),c) for c in candidates)
 if ranks[0][0]==ranks[1][0]:return None,0
 return ranks[0][1],(ranks[1][0]-ranks[0][0])*.5
rows=[];groups=defaultdict(list)
for job,a,b,peak in map(json.loads,open('data.jsonl')):
 tag,W,gam,h,offset,pair=job
 for t in [10,20,40,70]:
  for kind in ['known','unknown']:
   cand=[x for x in traces if kind=='unknown'or x[0]==W]
   for q,y in enumerate([a,b]):
    sel,margin=decide(y,cand,t)
    rows.append([tag,W,gam,h,q,t,kind,sel,margin])
    groups[tag,t,kind].append((sel==(W,q),sel==None,margin))
for k,v in groups.items():
 if k[0]=='main'or k[1]==70:print(*k,'trials / correct / blank / min margin',len(v),sum(r[0]for r in v),sum(r[1]for r in v),min(r[2]for r in v))
Path('identification.json').write_text(json.dumps(rows,separators=(',',':')))
