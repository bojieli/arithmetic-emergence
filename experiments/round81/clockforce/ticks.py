from tangent import *
def configurations_ticks():
 out=[]
 for direction in [1,-1]:
  for j in [0,10,-10]:
   c=cases()[0]
   c.update(**design(1,.16*direction))
   out.append(dict(c,i=200+len(out),bw=direction*120,j=j,direction=direction))
 return out
def acquire():
 code=Path('tangent.cu').read_text().replace('if(t%8==0){','if(true){')
 assert code!=Path('tangent.cu').read_text()
 launch.remote=launch.remote.replace(Path('force.cu').read_text(),code)
 # Uniform sample count differs from the primary acquisition.
 driver=Path('launch.py').read_text().split('def run(c):')[1].split('if __name__')[0]
 namespace=vars(launch).copy()
 exec('def run(c):'+driver.replace("c['steps']//8+1","c['steps']+1"),namespace)
 for c in configurations_ticks():namespace['run'](c)
def load_ticks(c):
 x=[list(map(float,t.split())) for t in Path("raw%d.txt"%c['i']).read_text().splitlines()]
 assert len(x)==321 and all(len(s)==111 and s[1]==i and s[0]==c['i'] and all(map(isfinite,s)) for i,s in enumerate(x))
 for t in x:t[10]=t[2]*.2+remainder(t[10]-t[2]*.2,100.)
 return x
def rates(d,e,offset):
 q=[i for i in range(len(d)) if offset==8 or i%8==offset]
 def fit(v,k):return statistics.linear_regression([i*.2 for i in v],[d[i][k]-e[i][k] for i in v]).slope
 bend=fit([i for i in q if i>=240],8)-fit([i for i in q if i<=80],8)
 return dict(bend=bend,w=fit(q,10))
def angles(d,e):
 out={}
 for k in ['projection','center']:
  def z(x):return complex(*x[3:5]) if k=='projection' else complex(*x[59:61])
  row=[-cmath.phase(z(x)/z(y)) for x,y in zip(d,e)]
  assert max(map(abs,row))<.001
  out[k]=row
 return out
def evaluate():
 out=[]
 for c in configurations_ticks():
  d=load_ticks(c)
  if c['j']==0:e=d
  elif c['j']==10:p=d
  else:
   group=dict(direction=c['direction'])
   a=angles(p,e);b=angles(d,e)
   for k in a:
    odd=[.5*(x-y) for x,y in zip(a[k],b[k])]
    even=[.5*(x+y) for x,y in zip(a[k],b[k])]
    group[k]=dict(odd_peak=max(map(abs,odd)),even_peak=max(map(abs,even)),odd_end=odd[-1],even_end=even[-1])
   series=[]
   for j in range(9):
    u=rates(p,e,j);v=rates(d,e,j)
    series.append({k:dict(odd=.5*(u[k]-v[k]),even=.5*(u[k]+v[k])) for k in u})
   group['offsets']=series[:8];group['all']=series[-1]
   out.append(group)
 print(out[0]['all'],out[1]['all'])
 print(out[0]['center'],out[0]['projection'])
 print(min(v['bend']['even'] for k in out for v in k['offsets']),max(v['bend']['even'] for k in out for v in k['offsets']))
 Path('ticks.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
 for line in Path('ticks.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 if '--generate' in sys.argv:acquire()
 evaluate()
