from acquire import *
import math,cmath,hashlib
from collections import Counter
delta=math.tau/5
K0=.20890894205034952
def coeff(v):return .4*sum(z*cmath.exp(-1j*delta*i) for i,z in enumerate(v))
def dec(z,t):
 return None if z is None or abs(z)<=t else round(cmath.phase(z*z)/delta)*3%5
def read(name):
 v=array('d',Path(name).read_bytes())
 if sys.byteorder!='little':v.byteswap()
 return v
def predict(a,b,d,law,offset,g,pr):
 k=K0/d**2;H=1+K0-k
 rho=math.tau*offset/(50*d)
 def ax(w):
  def j(l):return 4*math.sin(w*l/2)**2
  return [k*j(1)+H*j(5),k*j(1),k*(4*j(1)+j(4))/5][law]
 power=(a>=0)*.01*(4*k+ax(rho))/25+(b>=0)*.01*(2*k+ax(delta+rho))/5
 power+=pr*pr*k*(5-math.sqrt(5))/2*(1+4*((math.sqrt(5)-1)/4)**2)/5
 return .04*g*.5*power
def analyze():
 raw=read('profiles.bin');md=read('modal.bin')
 i=h=0;out=[]
 for idx,((big,W,q),jobs) in enumerate(groups()):
  for a,b,d,l,offset,g,pr,end in jobs:
   target=None if min(a,b)<0 or not g else q*a*b%5
   for j in range(6 if idx<3 else 3 if idx<5 else 5):
    n,peak,theta,*v=raw[i:i+18];i+=18
    z=[complex(x,y) for x,y in zip(v[5:10],v[10:15])]
    c=sum(z)/5
    r=dict(idx=idx,W=W,q=q,a=a,b=b,d=d,l=l,off=offset,g=g,probe=pr,target=target,j=j,t=n*.2/d,peak=peak,v=v,
     neutral=coeff(v[:5]),clock=c,angle=coeff([cmath.phase(x*c.conjugate()) for x in z]) if pr else None,
     intensity=coeff([abs(x/c)**2 for x in z]) if pr else None,mean=sum(v[:5])/5)
    if offset:
     f=md[h:h+15];h+=15
     z=[complex(x,y) for x,y in zip(f[5:10],f[10:15])]
     m=sum(z)/5
     w=[(x-m)/(1+m) for x in z]
     r['modal']=dict(neutral=coeff(f[:5]),clock=1+m,angle=coeff([cmath.phase(1+x) for x in w]),intensity=coeff([2*x.real+abs(x)**2 for x in w]),mean=sum(f[:5])/5)
     if j==0:r['pred']=predict(a,b,d,l,offset,g,pr)
    out.append(r)
 assert h==len(md) and i==len(raw)
 def key(r,a,b):return (r['idx'],a,b,r['d'],r['l'],r['off'],r['g'],r['probe'],r['j'])
 index={key(r,r['a'],r['b']):r for r in out}
 for r in out:
  if r['probe'] and r['g']:
   ref=index[key(r,-1,-1)]
   r['shift']=cmath.phase(r['clock']*ref['clock'].conjugate())
   if r['off']:r['modal']['shift']=cmath.phase(r['modal']['clock']*ref['modal']['clock'].conjugate())
 return out
def report(rows):
 print('peak',max(r['peak'] for r in rows))
 for name in ['results','modal']:
  path=Path(f'../../round126/joint/{name}.json')
  print(name,hashlib.sha256(path.read_bytes()).hexdigest())
  old=json.loads(path.read_text())
  lookup={(r['q'],r['a'],r['b'],r['d'],r['g'],r['probe'],r['j']):r if name=='results' else r['exact'] for r in old if r['tag']=='main'}
  for l in [0,2]:
   pairs=[(r,lookup[r['q'],r['a'],r['b'],r['d'],r['g'],r['probe'],r['j']]) for r in rows if r['idx']<3 and r['l']==l and (r['probe'] or name=='results')]
   for k in ['neutral','angle','intensity']:
    s=[(r,complex(*v[k])) for r,v in pairs if r[k]!=None and r['j']>0]
    print(name,l,k,'changed',*[sum(dec(r[k],t)!=dec(u,t) for r,u in s) for t in [1e-12,1e-10]],'err',max(abs(r[k]-u) for r,u in s))
   if name=='modal':print('shift err',max(abs(r['shift']-v['delta']) for r,v in pairs if r['j']==4 and r['target']!=None))
 for idx in [3,4]:
  print('lift vs full quotient',idx,max(abs(x-y) for a in rows if a['idx']==idx for b in rows if b['idx']==4 and b['l']==0 and (a['a'],a['b'],a['j'])==(b['a'],b['b'],b['j']) for x,y in zip(a['v'],b['v'])))
 for source in ['tile','ramp','modal']:
  for l in ([2] if source=='tile' else [0,1,2]):
   for k,j in [('neutral',2),('angle',4),('intensity',4)]:
    v=[r for r in rows if r['j']==j and r['l']==l and r['probe'] and (r['idx']<3 if source=='tile' else bool(r['off']))]
    def val(r):return r['modal'][k] if source=='modal' else r[k]
    live=[r for r in v if r['target']!=None];omit=[r for r in v if r['target']==None]
    print(source,l,k,len(live),*[Counter(None if dec(val(r),t)==None else (dec(val(r),t)-r['target'])%5 for r in live) for t in [1e-12,1e-10]],'minimum',min(abs(val(r)) for r in live),'nulls',len(omit),max(abs(val(r)) for r in omit))
 ramp=[r for r in rows if r['off']]
 print('tick 1',*[max(abs((r if mode==0 else r['modal'])['mean']-r['pred']) for r in ramp if r['j']==0) for mode in (0,1)])
 print('departure err',*[max(abs(r[k]-r['modal'][k]) for r in ramp if r['target']!=None and r['j']==(2 if k=='neutral' else 4)) for k in ('neutral','angle','intensity','shift')])
 for d in [1,2,4,8]:
  for l in [0,1,2]:
   sample=[r for r in ramp if r['d']==d and r['l']==l and r['a']==2 and r['b']==2 and r['g']]
   print(d,l,*[[r['modal'][k]*(d*d if k=='mean' else 1) if k!='neutral' else abs(r['modal'][k]) for r in sample if r['j']==j] for k,j in [('mean',0),('neutral',2),('shift',4)]])
if __name__=='__main__':
 r=analyze()
 report(r)
 Path('observations.json').write_text(json.dumps(r,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
