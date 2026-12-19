import hashlib,json
from pathlib import Path
for name,hsh in files.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==hsh
src=Path('analyze.py').read_text()
exec(src.split('def process(')[0])
exec(src[src.index('gains=json.loads'):src.index('digest,rows=run')])
orig=run
key='  clean=a[:,i,13:]'
assert src.count(key)==1
base=[];fresh=[];anchored=[]
prefix_errors=[]
prefix={}
observed_line='   observed=X+rng.uniform(-noise,noise,X.shape)'
assert src.count(observed_line)==1
adjusted=src.split('def empty_shift(')[0].replace('def run(name):','def independent(name):').replace(key,'''  if i:
   tag=[0,1,2,5,6][i]+(2 if i in (1,2) and weak==.01 else 0)
   rng=np.random.default_rng([1470,seed,tag,round(h*10),round(d*1e5)])
'''+key)
exec(adjusted)
norms={}
def harmonic(q,m):
 z=q[8:-8]-1j*velocity(q)/m
 t=np.arange(-8,9)/2
 c=np.cos(t*m);s=np.sin(t*m)
 X=np.column_stack([np.ones(17),c,s,t*c,t*s,np.cos(3*t*m),np.sin(3*t*m)])
 target=np.array([[1.,1,0,0,0,1,0],[0,0,m,1,0,0,3*m]])
 W=target@np.linalg.pinv(X)
 assert abs(W@X-target).max()<1e-10
 norms[str(round(float(m),8))]=np.linalg.norm(W,axis=1).tolist()
 for j in ([0,2384,2400,len(z)-1] if all_times else [len(z)-1]):z[j]=(W[0]-1j*W[1]/m)@q[j:j+17]
 return z
keyz="z=q[8:-8]-1j*velocity(q)/m"
assert adjusted.count(keyz)==1
exec(adjusted.replace("def independent(", "def fitted(").replace("observe(", "fitted_observe(").replace(keyz,"z=harmonic(q,m)"))

samples={};pool={};all_times=True
def capture(i,weak,noise,observed):
 if i>2:return
 k=(noise,i if i==0 else i+(2 if weak==.01 else 0))
 if k in samples: assert np.array_equal(samples[k],observed[:2401])
 else:samples[k]=observed[:2401].copy()
def install(label,shared):
 text=adjusted.replace("def independent(", "def "+label+"(").replace("observe(",label+"_observe(").replace(keyz,"z=harmonic(q,m)")
 text=text.replace(observed_line,observed_line+'\n   capture(i,weak,noise,observed)')
 if shared:
  assert text.count('continuous(observed,h)')==1 and text.count('solve(trace[:2401],h,lam)')==1
  text=text.replace('continuous(observed,h)','continuous(pool[noise],h)').replace('solve(trace[:2401],h,lam)','solve(mean_trace,h,lam)').replace('def pooled_observe(trace,h,lam):','def pooled_observe(trace,h,lam,mean_trace):').replace('pooled_observe(observed,h,estimate)','pooled_observe(observed,h,estimate,pool[noise])')
 exec(text,globals())
install('single',False)
install('pooled',True)
for name in names:
 x=json.loads(Path(name).read_text())
 digest,rows=single(name)
 assert digest==x['sha256']==hashes[name]
 fresh.append(rows)
 raw=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 prefix_errors.append(float(abs(raw[:2417,1:,13:]-raw[:2417,:1,13:]).max()))
 assert max(prefix_errors)<1e-10
 clean_end={}
 for j in [0,3,4]:
  q=(raw[:,j,138:263]-1)@proj
  age,valid=readout(q[8:-8]-1j*velocity(q)/mass)
  assert valid
  clean_end[j]=age[-1]
 base.append(x['rows'])

assert len(samples)==10
for noise in [1e-6,1e-5]:
 pool[noise]=np.mean([samples[noise,i] for i in range(5)],axis=0)
same=[]
for name,rows in zip(names,fresh):
 digest,a2=pooled(name)
 assert digest==hashes[name]
 for u,v in zip(rows,a2):
  assert u['physical']==v['physical']
  if u['exact'] and v['exact']:
   same.extend(abs(u[k]-v[k]) for k in ('age0','age1'))
 anchored.append(a2)
assert max(same,default=0)<1e-7
knots=tables['observer29400']
gain=np.array(gains['observer'][:2])
def mapped(x):
 y=x*gain
 assert (y>=0).all() and (y<knots[-1]).all()
 return np.array([np.interp(y[j],knots[:,j],knots.mean(axis=1)) for j in range(2)])
def vector(x):return np.array([x[0],x[1],x[0]-x[1]])
def weights(nodes,b):return np.array([np.prod([(b-u)/(v-u) for u in nodes if u!=v]) for v in nodes])
out=[]
for label,(a,b) in [('pooled',anchored),('four',fresh)]:
 assert a[:2]+a[6:]==b[:2]+b[6:]
 for n,noise in enumerate([1e-6,1e-5]):
  records=a[n::2]+b[n+2:6:2]
  for rule,ids in [('medium',[0,5,6]),('quartic',[0,1,2,5,6]),('fit2',[0,1,2,5,6])]:
   required=[records[i] for i in ids+[3,4]]
   ok=all(r['readout'] and r['identified'] for r in required)
   row=dict(noise=noise,scheme=label,rule=rule,covered=ok,error=None,correct=False)
   row['unidentified']=sum(not r['identified'] for r in required)
   row['unreadable']=sum(not r['readout'] for r in required)
   if ok:
    row['predictions']=[]
    ages=np.array([[r['age0'],r['age1']] for r in records],dtype=float)
    control=mapped(ages[0])
    errors=[];decisions=[];fixed=[];measured=[];truth_ok=[]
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
     row["predictions"].extend(pred.tolist())
     target=vector(mapped(ages[j])-control)
     truth=vector(mapped(clean_end[j])-mapped(clean_end[0]))
     fixed.append(float(abs(pred-truth).max()))
     measured.append(float(abs(target-truth).max()))
     truth_ok.append(bool(np.array_equal(abs(pred)<=.05,abs(truth)<=.05)))
     errors.append(float(abs(pred-target).max()))
     decisions.append(bool(np.array_equal(abs(pred)<=.05,abs(target)<=.05)))
    row.update(clean=max(fixed),measurement=max(measured),cleanOK=all(truth_ok),error=max(errors),correct=all(decisions),gain=float(np.sqrt(1+w@w)))
   out.append(row)
print(json.dumps(dict(matched=len(same),delta=max(same,default=0),prefix=max(prefix_errors),seed=a[0]['seed'],h=a[0]['h'],dt=a[0]['dt'],rows=out),allow_nan=False))
