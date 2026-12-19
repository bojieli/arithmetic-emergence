from run import *
d=math.tau/5
import cmath
from collections import defaultdict
def R(t):return cmath.exp(1j*t*d)
levels=[abs(R(k)+cmath.exp(.181j))for k in range(5)]
lib={(i,j):R(i)+cmath.exp(.181j)*R(j)for i,j in itertools.product(range(5),repeat=2)}
def decode(z,lib):
 k=min(lib,key=lambda k:abs(z-lib[k]))
 return k if abs(z-lib[k])<.09 else None
def evaluate(job,y,W):
 D,q,a,b,c,v,m,L,nt,g,phi,eta,t,u,amp,shift=job
 A=q*a*b%5;B=q*c*v%5
 target=cmath.exp(1j*t)*R(A) if m&3==3 else 0
 if m&12==12:target+=cmath.exp(1j*u)*R(B)
 if not g:target=0
 obs=sum(x*w for x,w in zip(y[:-1],W,strict=True))
 valid=m==15 and g!=0
 pair=decode(obs,lib);diff=decode(abs(obs),dict(enumerate(levels)))
 return [pair==((A,B)if valid else None),diff==((A-B)%5 if valid else None),pair is None,diff is None,abs(obs-target),obs.real,obs.imag,y[-1]]
def report(out):
 for k,z in out.items():
  print(k,len(z),'pair and difference right,blank',*[sum(t[j]for t in z)for j in range(4)],'max Δ,peak',max(t[4]for t in z),max(t[-1]for t in z))
if __name__=='__main__':
 weights=[[complex(*z)/.00032 for z in w]for w in json.loads(Path('weights.json').read_text())]
 out=defaultdict(list)
 for archive in ('../../round197/apart/data.gz','data.gz'):
  legacy=archive!='data.gz'
  for k,jobs,rows in map(json.loads,gzip.open(archive)):
   for j,r in zip(jobs,rows,strict=True):
    for i in sorted(set([0,{2:0,4:1,8:2}[j[0]]]+([3]if j[0]==2 else []))):
     out[('old' if legacy else '')+str(k)+'/'+str(i)].append(evaluate(j,r,weights[i]))
 for k,jobs in panels():assert len(out[k+'/0'])==len(jobs)
 report(out)
 for n,i in [(2,0),(4,1),(8,2)]:
  x,y=[out['box'+str(n)+'_'+str(s)+'/'+str(i)]for s in [36,60]]
  print(n,'box effect',max(abs(complex(*a[5:7])-complex(*b[5:7]))for a,b in zip(x,y)))
 Path('results.json').write_text(json.dumps(out))
