from proof import *
from array import array
import sys,math
K0=.20890894205034952
def ratio(u,v,r):
 s=sorted(u);g=[b-a for a,b in zip(s,s[1:])]
 j=g.index(max(g))
 if j not in (1,2) or g[j]==0:return None
 z=sorted(x*(1 if j==2 else -1) for x in v)
 return [(x-z[0])/(g[j]*r*r) for x in z[1:3]]
def decode(data,r):
 f=[]
 for j in range(2):
  q=ratio(data[j],data[2+j],r)
  if q is None:return False
  f.extend(q)
 return all(1.5<=u<=2.5 for u in f)
def expected(tag,x):
 a,b,d=[int(tag[q]) for q in (x,-x,2*x)]
 if not a:return None
 v=Counter(z%5 for z in [-a,2*a,b,d]);s=sorted(v[k] for k in range(5) if k not in [0,a])
 return [s[1]-s[0],s[2]-s[0]]
def analyze():
 Z=array('d');Z.frombytes(Path('raw.bin').read_bytes())
 if sys.byteorder!='little':Z.byteswap()
 assert len(Z)==2*6*625*8*20 and all(math.isfinite(z) for z in Z)
 idx=0;out={}
 for bits in (64,32):
  for d in (1,2,4,8,16,32):
   r=.04*K0/d**2;cases={}
   def add(name,tag,v):
    g=cases.setdefault(name,dict(false_positive=0,false_negative=0,total=0,max_error=0.,max_target=0.))
    pred=decode(v,r);yes=affine(tag);g['total']+=1
    g['false_positive']+=int(pred and not yes);g['false_negative']+=int(yes and not pred)
    for j,x in enumerate([1,-1]):
     e=expected(tag,x)
     if e is None:continue
     q=ratio(v[j],v[2+j],r)
     u=1.e10 if q is None else max(abs(a-b) for a,b in zip(q,e))
     g['max_error']=max(g['max_error'],u)
     if yes:g['max_target']=max(g['max_target'],u)
   for tag in tags:
    vals=[]
    for key in ('linear','rough','+.001','-.001','+.01','-.01','+.1','-.1'):
     v=[list(Z[idx+5*j:idx+5*j+5]) for j in range(4)];idx+=20;vals.append(v)
     add(key,tag,v)
    for j,label in enumerate(('.001','.01','.1')):
     p,q=vals[2+2*j:4+2*j]
     for kind,f in [('paired',list),('sorted',sorted)]:
      v=[[.5*(a+b) for a,b in zip(f(x),f(y))] for x,y in zip(p,q)]
      add(kind+label,tag,v)
    if bits==64:
     # Apply shuffled labels, additive backgrounds and station-specific gains,
     # before final quantization of simulated detector readings.
     for precision in (None,32,64):
      raw=[]
      for j,x in enumerate(vals[0]):
       g=(-.73,.56)[j%2]
       y=[g*t+(.3125+.0625*j if precision else 0.) for t in x]
       if precision==32:y=list(array('f',y))
       h=(3*j+2)%5;raw.append(y[h:]+y[:h])
      add('offset'+str(precision),tag,raw)
     # deterministic errors covering every component, bounded by 90% of the proven radius
     E=.9*r**4/(4+10*r*r)
     add('bounded',tag,[[z+E*math.sin(37*j+13*k+int(tag)) for k,z in enumerate(x)] for j,x in enumerate(vals[0])])
     if tag=='01001':
      assert not decode(vals[0],r)
      assert decode(vals[0][:2]+[[2*q for q in z] for z in vals[0][2:]],r)
   print(bits,d,'errors',[(k,v['false_negative'],v['false_positive']) for k,v in cases.items() if v['false_negative'] or v['false_positive']])
   out[f'{bits}/{d}']=cases
 assert idx==len(Z)
 Path('scores.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':analyze()
