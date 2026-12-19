from run import *
import cmath
delta=math.tau/5
def rotation(x):return cmath.exp(1j*delta*x)
def signal(i,j):return rotation(i)+cmath.exp(.181j)*rotation(j)
library={(i,j):signal(i,j)for i,j in itertools.product(range(5),repeat=2)}
levels={q:abs(signal(q,0))for q in range(5)}
def nearest(z,lib):
 k=min(lib,key=lambda k:abs(lib[k]-z))
 return k if abs(lib[k]-z)<.09 else None
def sep(lib):return min(abs(a-b)for a,b in itertools.combinations(lib.values(),2))
print('minimum separation',sep(library),sep(levels))
out=[]
for D,m,jobs,raw in map(json.loads,gzip.open('data.gz')):
 rows=[]
 for r,job in zip(raw,jobs,strict=True):
  a,b,c,d=job[:4];u=a*b%5;v=c*d%5
  obs=complex(*r[12:14])/(gain*.032*.01)
  ideal=cmath.exp(1j*job[12])*(rotation(u)+cmath.exp(1j*job[11])*rotation(v))
  match=nearest(obs,library);scalar=nearest(abs(obs),levels)
  target=((u+int(m==16))%5,(v+int(m==16))%5)
  rows.append([match==target,scalar==(u-v)%5,match is None,scalar is None,abs(obs-ideal),match,scalar,u,v])
 assert len(rows)==625
 print(m,'pair, radial, pair blank, radial blank',*[sum(r[i]for r in rows)for i in range(4)],'max residual',max(t[4]for t in rows)if m>=15 else None)
 out.append([m,rows])
assert len(out)==8
Path('results.json').write_text(json.dumps(out))
