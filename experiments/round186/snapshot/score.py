from run import *
import cmath
delta=math.tau/5
levels=[abs(cmath.exp(1j*delta*q)+cmath.exp(.181j))for q in range(5)]
def decide(z):
 q=min(range(5),key=lambda i:abs(z-levels[i]))
 return q if abs(z-levels[q])<.09 else 5
def score(sample,jobs,q,m,gain):
 out=[]
 for job,r in zip(jobs,sample,strict=True):
  a,b,c,d=job[:4];assert len(r)==14 and r[8:10]==r[12:]
  want=q*(a*b-c*d)%5 if m>=15 else 5
  mask=m if m<=15 else 15
  ideal=(cmath.exp(1j*delta*q*a*b)if mask&3==3 else 0)+(cmath.exp(1j*(delta*q*c*d+job[11]))if mask&12==12 else 0)
  obs=[complex(*r[2*i:2*i+2])/(.032*job[14]**2*gain)for i in range(5)]
  mag=abs(obs[2]);margin=.09-abs(mag-levels[want]) if want<5 else min(abs(mag-l)for l in levels)-.09
  out.append([want,[decide(abs(z))for z in obs],abs(obs[2]-ideal),mag,margin])
 assert len(out)==625
 print(q,m,'correct',*[sum(x[0]==x[1][j]for x in out)for j in range(5)],'blank',sum(x[1][2]==5 for x in out),'max ΔZ',max(x[2]for x in out),'min margin',min(x[4]for x in out))
 if q==0:print('max mag spread at fixed b,d',max(max(t)-min(t)for t in [[v[3]for j,v in zip(jobs,out)if j[1]==b and j[3]==e]for b,e in itertools.product(range(5),repeat=2)]))
 return out
if __name__=='__main__':
 x,W=json.loads(Path('launch.json').read_text())
 assert json.dumps(choose(1100)[0])==json.dumps(x)
 out=[[q,m,score(raw,jobs,q,m,x[2])]for q,m,jobs,raw in map(json.loads,gzip.open('data.gz'))]
 assert [(q,m)for q,m,v in out]==groups
 Path('results.json').write_text(json.dumps(out))
