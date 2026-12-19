from run import *
import power,cmath
base=sum([power.predict(i+1,0,797,W=W[4*i:4*i+4])[-1]for i in range(2)],[])
levels=[abs(cmath.exp(1j*k*math.tau/5)+cmath.exp(.181j))for k in range(5)]
def decide(z):
 q=min(range(5),key=lambda i:abs(z-levels[i]))
 return q if abs(z-levels[q])<.09 else 5
def detect(r):
 z=abs(complex(*r[:2]))/(gain*.032*.01)
 p=[v/w for v,w in zip(r[2:],base)]
 a,b=math.sqrt(p[0]*p[1]),math.sqrt(p[2]*p[3])
 corr=math.sqrt(max(0,2+(z*z-a*a-b*b)/(a*b)))
 return [decide(z),decide(corr),z,corr,a,b]
out=[]
for D,m,jobs,raw in map(json.loads,gzip.open('data.gz')):
 if m==0:
  with gzip.open('../../round192/scale/data.gz')as f:assert jobs==json.loads(list(f)[7])[2]
 rows=[]
 for r,job in zip(raw,jobs,strict=True):
  a,b,c,d,q=job[:5];assert len(r)%7==3
  want=q*(a*b-c*d)%5 if m!=3 else 5
  rows.append([want,[[int(r[i]),*detect(r[i+1:i+7])]for i in range(0,len(r)-3,7)],r[-3:]])
 assert len(rows)==(25 if m!=4 else 625)
 print(m,'unique time',sum(len(s)==1 and s[0][0]==797 for t,s,r in rows),'right raw,corr',*[sum(len(s)==1 and s[0][0]==797 and s[0][i]==t for t,s,r in rows)for i in [1,2]],'wrong raw,corr',*[sum(sum(x[i]!=5 and x[i]!=t for x in s)for t,s,r in rows)for i in [1,2]],'extra',[(t,x[:3])for t,s,r in rows for x in s if x[0]!=797][:5])
 print('max at, min elsewhere',max(r[2][0]for r in rows),min(r[2][1]for r in rows))
 out.append([m,rows])
assert len(out)==5
Path('results.json').write_text(json.dumps(out))
