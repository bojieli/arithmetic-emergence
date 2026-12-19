from blind import *
from collections import defaultdict
from statistics import median
p=Path('predictions.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()==Path('commit.sha256').read_text().split()[0]
keys=json.load(open('key.json'));records=json.load(open('records.json'));rows=json.load(open(p))
print('cases',len(keys),'peak',max(v[-1]for v in keys))
def classify(lam):return 0 if lam<5e-6 else 1 if lam>1-5e-6 else 2
groups=defaultdict(list);allerr=[];special=defaultdict(list)
trial=[]
for i,sd,P in rows:
 seed,hidden,name,scale,j,forecast,peak=keys[i];m,q,w,K,g,l,eta,t=j
 if not sd:
  y=exact(K,m,g,l,eta,t,[scale*a for a in H+[test]])
  truth=sum(([v+u,v-u]for u,v in y),[])
  allerr.extend(abs(a-b)for a,b in zip(truth,records[i][2]+forecast))
  if not seed:special[name].append((j,records[i][2],P))
 if not seed:continue
 ok=P['accepted'];mr=P['m']==m
 gl=abs(P['lam']-l);gg=abs(P['g']-g);tt=abs(P['t']-t);kk=abs(P['K']-K)
 fc=max(abs(a-b)for a,b in zip(P['forecast'],forecast))
 good=bool(g and mr and gl<1e-5 and gg<1e-5 and tt<1e-4 and kk<1e-8 and fc<1e-10)
 cls=classify(l)==classify(P['lam'])
 rec=[int(x)for x in [ok,good,ok and good,ok and not good,mr,cls,ok and cls]]+[gl,gg,tt,kk,fc,P['loss'],P['gap'],abs(P['six']-eta)]
 trial.append([i,sd,*rec])
 if scale!=1:groups['weak'].append(rec);continue
 kind='active' if g else 'inactive'
 arm='hidden'if hidden else 'fixed'
 if sd==0:
  groups[f'{arm} {kind} {seed}'].append(rec)
  groups[f'{arm} {name}'].append(rec)
 groups[f'{arm} {kind} {sd}'].append(rec)
print('formula maximum discrepancy',max(allerr))
for name,v in special.items():
 (j,x,w),(k,y,t)=v
 print('special',name,j,k,'max difference for first pair, all',dist(x[:2],y[:2]),max(abs(a-b)for a,b in zip(x,y)),w['accepted'],t['accepted'])
print('N, accepted, forced joint, accepted joint, false accepted, forced m, forced class, accepted class; max forced abs errors lambda, gamma, t, K, forecast, fit; min gap; max sextic error')
for name,v in sorted(groups.items()):
 print(name,len(v),*[sum(r[i]for r in v) for i in range(7)],*['%.4g'%max(r[i]for r in v) for i in range(7,13)],'%.4g'%min(r[13]for r in v),'%.4g'%max(r[14]for r in v))
Path('results.json').write_text(json.dumps(trial,separators=(',',':')))
