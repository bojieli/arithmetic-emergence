from pathlib import Path
import hashlib,json
src=Path('analyze.py').read_text()
exec(src.split('def run(')[0])
import calibrate
text=Path('calibrate.py').read_text()
maps={}
for p in [1,2,4]:
 formula=f'(h**{p}-.5**{p})/(1-.5**{p})'
 assert text.count('(h*h-.25)*(c-f)/.75')==1
 ns=vars(calibrate).copy()
 exec(text[text.index('def mapped('):].replace('(h*h-.25)*(c-f)/.75',formula+'*(c-f)'),ns)
 maps[p]=ns['mapped']
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 data=json.loads(Path(name).read_text())
 rows=[]
 for i in [2,3,4]:
  x=data['rows'][10+2*i]
  seed,h,d=x['seed'],x['h'],x['dt']
  assert x['noise']==1e-6 and x['stop']==29400 and x['eps']==[0,.001,.003,.006,.01][i]
  z=a[:,i,5:9:2]+1j*a[:,i,6:9:2]-1j*(a[:,i,9:13:2]+1j*a[:,i,10:13:2])/mass
  phase=np.unwrap(np.angle(z),axis=0)
  ages={'site':(phase[2400:]-phase[2400])/((phase[2400]-phase[0])/1200)}
  if x['readable']:
   rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
   X=a[:,i,13:].reshape(-1,3,125)[:,:,rng.permutation(125)]
   n=1e-6
   X[:9601]+=rng.uniform(-n,n,X[:9601].shape)
   X[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),10]).uniform(-n,n,X[9601:].shape)
   age,ok=readout(observe(X,h,x['estimate'])[3])
   assert ok
   ages['observer']=age
  good=bool(x['identified'] and x['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
  for power,fn in maps.items():
   vals={};checks=[]
   for loc,y in ages.items():
    test=fn(y,loc,h)
    for field in ['Gap','Pair','Individual']:
     key='pred'+loc+field
     vals[loc+field]=test[key]
     if power==2:checks.append(abs(test[key]-x[key]))
   assert max(checks,default=0)<1e-8
   gap=max(v for k,v in vals.items() if k.endswith('Gap')) if len(ages)==2 else None
   rate=max(v for k,v in vals.items() if not k.endswith('Gap')) if len(ages)==2 else None
   rows.append(dict(seed=seed,h=h,dt=d,eps=x['eps'],power=power,other=good,gap=gap,rate=rate,passed=bool(good and gap is not None and gap<=.05 and rate<=.0005),checks=len(checks),error=max(checks,default=0),**vals))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
