"""R60 instantaneous direction test. Binary blocks are a text metadata line and 2601 little endian double pairs."""
from pathlib import Path
import math,cmath,struct,sys,json,hashlib
from collections import defaultdict
root=Path('../../round59/directions')
def decode(z,t=1e-24):
 return 3*round(5*cmath.phase(z)/math.tau)%5 if abs(z)>t else None
def iround(x):return (1 if x>=0 else -1)*int(abs(x)+.5)
def analyze(axis,m):
 archive={}
 for line in (root/f'{axis}-{m}.txt').read_text().splitlines():
  q=list(map(float,line.split()))
  archive[tuple(map(int,q[2:6]))]=q
 ref={}
 if m==150:
  for line in Path('../instant/samples.txt').read_text().splitlines()[:450]:
   q=line.split();ref[tuple(map(int,q[1:5]))]={int(q[i]):complex(*map(float,q[i+1:i+3])) for i in range(17,len(q),3)}
 rows=[];deltas=[];signals=[];powers=[];strips=[]
 path=Path(f'{axis}-{m}.bin')
 with path.open('rb') as stream:
  while header:=stream.readline():
   h=list(map(float,header.split()));assert len(h)==20
   key=tuple(map(int,h[2:6]));blank,a,b,t=key
   deltas.append(max(abs(z-y) for z,y in zip(h,archive[key])))
   assert h[:2]==[axis,m]
   x,w=h[8:10];a0=iround(x);b0=iround(w)
   bins=[defaultdict(complex) for i in range(5)]
   D=0j;E=0;Q=0j
   buf=stream.read(51*51*16);assert len(buf)==51*51*16
   for k,(re,im) in enumerate(struct.iter_unpack('<dd',buf)):
    X=a0+k%51-25; W=b0+k//51-25
    z=complex(re,im)
    if not z:continue
    rho=math.hypot(X-x,W-w)
    assert rho<25+1e-9
    D+=z;E+=abs(z)**2;Q+=z*z
    for bucket,i in zip(bins,(X,W,X+W,X-W,int(rho))):bucket[i]+=z
   signals.append(abs(D-complex(*h[-2:])));powers.append(abs(E-h[15]))
   if m==150:
    for W,z in bins[1].items():strips.append(abs(z-ref[key][W%300]))
   rec={'original':(D*D,abs(D)**2),'point':(Q,E)}
   for name,bucket in zip(('X','W','plus','minus','radial'),bins):
    rec[name]=(sum(z*z for z in bucket.values()),sum(abs(z)**2 for z in bucket.values()))
   terms=[q/e for q,e in (rec[s] for s in ('X','W','plus','minus')) if e>1e-24]
   rec['symmetric']=(sum(terms),len(terms))
   rec['along']=rec[('W','X','plus')[axis]];rec['across']=rec[('X','W','minus')[axis]]
   readers={}
   for name,(q,e) in rec.items():
    pred=decode(q,1e-12 if name=='symmetric' else 1e-24)
    readers[name]=dict(pred=pred,correct=pred==a*b%5,coherence=abs(q)/e if e else None,Q=[q.real,q.imag])
   spatial=h[11]>max(h[10]/2,2*h[12],2*h[13],archive[1,a,b,t][11]) if not blank else None
   rows.append(dict(axis=axis,m=m,blank=blank,a=a,b=b,time=t//5,spatial=spatial,readers=readers))
 assert len(set((r['blank'],r['a'],r['b'],r['time']) for r in rows))==len(rows)==(18 if m==150 else 450)
 errs=dict(archive=max(deltas),signal=max(signals),power=max(powers),strip=max(strips,default=0))
 print(axis,m,errs)
 assert max(errs.values())<1e-7
 if m==150:assert all(r['readers']['W']['correct'] for r in rows if not r['blank'])
 return dict(axis=axis,m=m,errors=errs,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),rows=rows)
if __name__=='__main__':
 z=[analyze(0,150)]
 if '--check' in sys.argv:sys.exit()
 for axis in [0,1,2]:
  if Path(f'{axis}-300.bin').exists():z.append(analyze(axis,300))
 if len(z)==4:Path('results.json').write_text(json.dumps(z,indent=1,allow_nan=False)+'\n')
