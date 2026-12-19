from run import *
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
 W=[complex(*w)for w in json.loads(Path('fit.json').read_text())[-1]]
 out=defaultdict(list)
 for m,jobs,rows in map(json.loads,gzip.open('data.gz')):
  out[m].extend(evaluate(j,r,W)for j,r in zip(jobs,rows,strict=True))
 assert [len(t)for t in out.values()]==[625,125,125,125,125,25,625]
 report(out);Path('results.json').write_text(json.dumps(out))
