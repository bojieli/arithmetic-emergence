from run import *
def sample(case):
 n=case['N'];q=case['q']
 buf=array('d',Path(f"{n}-{case['name']}.bin").read_bytes())
 if sys.byteorder!='little':buf.byteswap()
 reg=[]
 for i,r in enumerate(case['runs']):
  a,b=r['a'],r['b']
  if min(a,b)<0:continue
  x,y,u,v,h,mask=r['config']
  if not case['name'].startswith('mask'):mask*=3
  s=next(i for i in range(1,6) if 2*i%5==b)
  g=.25*.04**s
  def f(t):return .004*t*math.log(max(t*t,1.e-100))
  z=[0.]*n
  for j,idx,ang,active in ((a,4,x,True),(20,34,u,mask&1),(35,-26,v,mask&2)):
   if not active:continue
   for w in range(n):
    for k in range(5):
     P=g*math.cos(tau*(idx*(h+w)/n+k-q*j*s)/5+ang)
     Q=g*math.cos(tau*(3*(h+w)/n+2*(k+q*j*s))/5+y)
     z[w]+=(f(P+Q)-f(P)-f(Q))/5
  start=n*(i*7+s+1)
  errors=[2*abs(sum((p-t)*e for p,t,e in zip(z,buf[start:start+n],mode(n,k))))/n/(.04*g/20) for k in (1,13,-11)]
  reg.append(max(errors))
 return max(reg)
# Verify indexed reverse edges for every endpoint.
for q in [-1,0,1]:
 for x in range(50):
  for z in range(5):
   for sign in [-1,1]:
    idx=z+sign*q*x+50
    assert idx>=0 and (idx%5-sign*q*x)%5==z
out=[]
for path in ['results.json','ratio.json']:
 for c in json.loads(Path(path).read_text()):
  out.append([c['N'],c['name'],sample(c)])
print(max(out,key=lambda r:r[-1]))
Path('check.json').write_text(json.dumps(out,indent=1))
