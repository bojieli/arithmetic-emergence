from config import *
from array import array
from collections import Counter
import cmath
op=json.loads(Path('operators.json').read_text())
limits=json.loads(Path('linear.json').read_text())
tau=json.loads(Path('previous.json').read_text())['threshold']
co=[cmath.exp(-2j*math.pi*k/5) for k in range(5)]
if hasattr(math,'sumprod'):dot=math.sumprod
else:dot=lambda a,b:math.fsum(u*v for u,v in zip(a,b))
def measure(row,T):
 u,v,w,z,r=(row[k::5] for k in range(5))
 q0=[a+b+c+d+e for a,b,c,d,e in zip(u,v,w,z,r)]
 q1=[a+b*co[1]+c*co[2]+d*co[3]+e*co[4] for a,b,c,d,e in zip(u,v,w,z,r)]
 q2=[a+b*co[2]+c*co[4]+d*co[1]+e*co[3] for a,b,c,d,e in zip(u,v,w,z,r)]
 a=max(abs(x[0]) for x in (q0,q1,q2))
 if abs(q0[0])<.1*a:return dict(state=0,score=None)
 q0=[x/q0[0] for x in q0]
 err=[0.,0.];valid=False
 for j,u in enumerate([q1,q2],1):
  if abs(u[0])<.1*a:continue
  valid=True
  y=[x/u[0] for x in u];re=[x.real for x in y];im=[x.imag for x in y]
  for t in T:
   z=complex(dot(t[0],re),dot(t[0],im))
   for k,v in enumerate([j,3-j]):
    err[k]=max(err[k],abs(z-dot(t[v],q0)))
 if not valid:return dict(state=0,score=None)
 m=min(err)
 return dict(state=int(m<=.9*tau)-int(m>=1.1*tau),score=m)
def study(d):
 tags0=[]
 for x in Path(d+'.log').read_text().splitlines():
  if x.startswith('start '):
   _,j,a,n,m=x.split();tags0.append((j,float(a),int(n),int(m)))
 assert tags0==[(tag,a,n,m) for a,n,m in settings for tag in tags]
 q=array('d');q.frombytes(Path(d+'.bin').read_bytes())
 if sys.byteorder!='little':q.byteswap()
 size=5*(160*int(d)+1)
 assert len(q)==size*len(tags0) and all(math.isfinite(x) for x in q)
 out={};err=0
 for i,(tag,a,n,m) in enumerate(tags0):
  key=f'{a}/{n}/{labels[m]}'
  s=measure(q[i*size:(i+1)*size],op[d]['band'])
  out.setdefault(key,{})[tag]=s
  if not n:err=max(err,abs(s['score']-limits[d][tag][labels[m]]['score']))
 print('linear maximum discrepancy',err)
 assert err<1.e-7
 for key,g in out.items():
  counts=Counter(x['state'] for k,x in g.items() if k!=r['ref'])
  print(d,key,g[r['ref']],counts)
 Path(d+'.json').write_text(json.dumps(out))
if __name__=='__main__':
 for d in sys.argv[1:] or ('1','2','4','8'):study(d)
