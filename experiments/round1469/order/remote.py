import hashlib,json
from pathlib import Path
for name,hsh in files.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==hsh
src=Path('analyze.py').read_text()
exec(src.split('def process(')[0])
exec(src[src.index('gains=json.loads'):src.index('digest,rows=run')])
fn=src[src.index('def process('):src.index(' rows=[]',src.index('def process('))]
exec(fn+' return ages\n')
raw=[];tests=[]
for name in names:
 dct=json.loads(Path(name).read_text())
 assert hashlib.sha256(Path(name).with_suffix('.raw').read_bytes()).hexdigest()==hashes[name]==dct['sha256']
 raw.append(process(name,dct['rows']))
 tests.append({(r['noise'],r['b']):r for r in dct['tests']})
meta=dct['rows'][0]
def forecast(y):
 c,p,m,q,r=y
 def pair(u,v,b):return b*(u-v)/2+b*b*((u-c)+(v-c))/2
 a=pair(p,m,sign*10)
 b=pair(q,r,sign*2)
 return [a,b,a+4.125*(b-a)]
def three(x):return np.column_stack((x,x[:,0]-x[:,1]))
def pk(x):return float(np.max(abs(x),initial=0))
out=[]
for noise in [0,1e-6,1e-5]:
 if any(len(r.get(noise,[]))!=5 for r in raw):continue
 v,w=raw[0][noise],raw[1][noise]
 for i in [0,3,4]:assert pk(v[i]-w[i])<1e-9
 start=2*(2600-(1204 if noise else 1200))
 loc='observer' if noise else 'site'
 table=tables[loc+'29400']
 mid=table.mean(1)
 gain=np.array(gains[loc][:2])
 def mapping(x):
  assert (x*gain>=table[0]).all() and (x*gain<table[-1]).all()
  return np.column_stack([np.interp(x[:,j]*gain[j],table[:,j],mid) for j in range(2)])
 def bins(x):return np.column_stack([np.searchsorted(table[:,j],x[:,j]*gain[j]) for j in range(2)])
 arr=np.array([v[0],v[1],v[2],w[1],w[2]])[:,start:]
 mapped=[mapping(a) for a in arr]
 base=bins(arr[0])
 for sign,i in [(1,3),(-1,4)]:
  target=mapping(v[i][start:])-mapped[0]
  for j,(a,b) in enumerate(zip(forecast(arr),forecast(mapped))):
   pred=arr[0]+a
   before=mapping(pred)-mapped[0]
   cross=bins(pred)!=base
   for k in [[1,2],[3,4],[1,2,3,4]][j]:cross|=bins(arr[k])!=base
   check=pk((before-b)[~cross])
   assert check<1e-8
   if j<2:
    r=tests[j][noise,sign*.02]
    for signal,prefix in [(b,'forecast'),(target,'')]:
     mean,diff=(r['forecastCommon'],r['forecastDiff']) if prefix else (r['common'],r['difference'])
     assert pk(signal[-1]-[mean+diff/2,mean-diff/2])<1e-8
    assert abs(pk(b-target)-r['error'])<1e-8
   row=dict(noise=noise,sign=sign,rule=['small','medium','quartic'][j],cross=int(cross.sum()),total=cross.size,terminalCross=int(cross[-1].sum()),check=check,change=pk(three(before-b)),endChange=pk(three(before-b)[-1]))
   for label,u in [('before',before),('after',b)]:
    e=three(u-target)
    row[label]=pk(e)
    row[label+'End']=pk(e[-1])
    row[label+'OK']=bool(np.array_equal(abs(three(u)[-1])<=.05,abs(three(target)[-1])<=.05))
   out.append(row)
print(json.dumps(dict(h=meta['h'],dt=meta['dt'],seed=meta['seed'],rows=out),allow_nan=False))
