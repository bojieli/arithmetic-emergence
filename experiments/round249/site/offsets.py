from signals import *
import itertools,subprocess,sys,collections
bank,_,_=matrix()
primary={k:v[3:81] for k,v in bank.items() if k[0]==2}
others={k:v[3:81] for k,v in bank.items() if k[0]!=2}
query=''.join(' '.join(map(str,(*k,x)))+'\n' for k in primary for x in range(12))
raw=subprocess.check_output([sys.argv[1]],input=query,text=True)
modes={}
for line in raw.splitlines():
 d,r,w,b,x,*u=map(float,line.split())
 modes.setdefault(tuple(map(int,(d,r,w,b))),{})[int(x)]=u[4:160:2]
def diff(u,v):return max(abs(x-y) for x,y in zip(u,v))
pool=[(k,0,v) for k,v in others.items()]
classes=collections.Counter()
for key,signals in modes.items():
 d,r,w,b=key
 assert diff(signals[0],primary[key])<1e-12
 expected=[];observed=[]
 for x,y in itertools.combinations(range(12),2):
  if ((x+y)*w)%r==0 or ((x-y)*w)%r==0:expected.append((x,y))
  if diff(signals[x],signals[y])<1e-12:observed.append((x,y))
 assert set(expected)<=set(observed)
 classes['unpredicted']+=len(set(observed)-set(expected))
 classes['predicted']+=len(expected)
 for x in range(12):
  if not any(b==x for a,b in expected):pool.append((key,x,signals[x]))
pairs=[(diff(v,y)*.5,k,x,g,z)for (k,x,v),(g,z,y) in itertools.combinations(pool,2) if k!=g and (k[0]==2 or g[0]==2)]
print('position equivalences',classes)
print('d2 representatives',len(pool)-len(others),'minimum against different tuple involving d2',min(pairs))
print('fails at 1e-7 error',sorted(set(k for m,k,x,g,z in pairs if m<=1e-7)))
