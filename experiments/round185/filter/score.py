from run import *
import cmath
d=math.tau/5
scale=.032*.1**2
levels=[abs(cmath.exp(1j*d*q)+cmath.exp(1j*math.pi/15))for q in range(5)]
def decide(z):
 q=min(range(5),key=lambda i:abs(z-levels[i]))
 return q if abs(z-levels[q])<.04 else 5
def evaluate(f,jobs,raw,q,m,amp=.1):
 w=f['weights'];data=[]
 for job,y in zip(jobs,raw,strict=True):
  a,b,c,e=job[:4]
  assert len(y)==2*len(w)+4 and y[-6:-4]==y[-2:]
  want=q*(a*b-c*e)%5 if m>=15 else 5
  obs=sum(v*complex(*y[j*2:j*2+2]) for j,v in enumerate(w))/(.032*amp**2)
  mag=abs(obs);label=decide(mag)
  mask=15 if m==16 else m
  exact=(cmath.exp(1j*d*q*a*b)if mask&3==3 else 0)+(cmath.exp(1j*(d*q*c*e+job[11]))if mask&12==12 else 0)
  margin=.04-abs(mag-levels[want]) if want<5 else min(abs(mag-z)for z in levels)-.04
  data.append([want,label,mag,abs(obs-exact),margin,obs.real,obs.imag])
 assert len(data)==625
 print(q,m,'correct,blank',sum(x[0]==x[1]for x in data),sum(x[1]==5 for x in data),'maxΔZ',max(x[3]for x in data),'radius',min(x[4]for x in data)*.032*amp**2/f['worst'])
 if q==0:print('max mag spread at fixed b,d',max(max(t)-min(t)for t in [[v[2]for j,v in zip(jobs,data)if j[1]==b and j[3]==e]for b,e in itertools.product(range(5),repeat=2)]))
 return data
if __name__=='__main__':
 f=json.loads(Path('filter.json').read_text())
 assert f==make(48)
 out=[[q,m,evaluate(f,jobs,raw,q,m)]for q,m,jobs,raw in map(json.loads,gzip.open('data.gz'))]
 assert [(q,m)for q,m,v in out]==groups
 Path('results.json').write_text(json.dumps(out))
