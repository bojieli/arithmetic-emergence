import hashlib,json
from pathlib import Path
for name,hsh in files.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==hsh
src=Path('analyze.py').read_text()
exec(src.split('def process(')[0])
exec(src[src.index('gains=json.loads'):src.index('digest,rows=run')])
orig=run
key='  clean=a[:,i,13:]'
assert src.count(key)==1
exec(src.split('def empty_shift(')[0].replace('def run(name):','def independent(name):').replace(key,'''  if i:
   tag=[0,1,2,5,6][i]+(2 if i in (1,2) and weak==.01 else 0)
   rng=np.random.default_rng([1470,seed,tag,round(h*10),round(d*1e5)])
'''+key))
base=[];fresh=[]
for name in names:
 x=json.loads(Path(name).read_text())
 digest,rows=independent(name)
 assert digest==x['sha256']==hashes[name]
 assert x['rows'][:2]==json.loads(json.dumps(rows[:2]))
 base.append(x['rows']);fresh.append(rows)
knots=tables['observer29400']
gain=np.array(gains['observer'][:2])
def mapped(x):
 y=x*gain
 assert (y>=0).all() and (y<knots[-1]).all()
 return np.array([np.interp(y[j],knots[:,j],knots.mean(axis=1)) for j in range(2)])
def vector(x):return np.array([x[0],x[1],x[0]-x[1]])
def weights(nodes,b):return np.array([np.prod([(b-u)/(v-u) for u in nodes if u!=v]) for v in nodes])
out=[]
for label,(a,b) in [('shared',base),('independent',fresh)]:
 assert a[:2]+a[6:]==b[:2]+b[6:]
 for n,noise in enumerate([1e-6,1e-5]):
  records=a[n::2]+b[n+2:6:2]
  for rule,ids in [('small',[0,1,2]),('medium',[0,5,6]),('quartic',[0,1,2,5,6]),('fit2',[0,1,2,5,6]),('fit3',[0,1,2,5,6])]:
   required=[records[i] for i in ids+[3,4]]
   ok=all(r['readout'] and r['identified'] for r in required)
   row=dict(noise=noise,scheme=label,rule=rule,covered=ok,error=None,correct=False)
   if ok:
    ages=np.array([[r['age0'],r['age1']] for r in records],dtype=float)
    control=mapped(ages[0])
    errors=[];decisions=[]
    for j in [3,4]:
     w=weights([round(records[i]['pulse']*1000) for i in ids],round(records[j]['pulse']*1000))
     if rule.startswith('fit'):
      degree=int(rule[-1])
      X=np.vander([records[i]['pulse']/.01 for i in ids],degree+1,increasing=True)
      target_powers=(records[j]['pulse']/.01)**np.arange(degree+1)
      w=np.linalg.lstsq(X.T,target_powers,rcond=None)[0]
      assert np.max(abs(w@X-target_powers))<1e-10
      assert np.max(abs(w-X@np.linalg.solve(X.T@X,target_powers)))<1e-10
     assert abs(w.sum()-1)<1e-10
     pred=vector(mapped(ages[0]+w@(ages[ids]-ages[0]))-control)
     target=vector(mapped(ages[j])-control)
     errors.append(float(abs(pred-target).max()))
     decisions.append(bool(np.array_equal(abs(pred)<=.05,abs(target)<=.05)))
    row.update(error=max(errors),correct=all(decisions),gain=float(np.sqrt(1+w@w)))
   out.append(row)
print(json.dumps(dict(seed=a[0]['seed'],h=a[0]['h'],dt=a[0]['dt'],rows=out),allow_nan=False))
