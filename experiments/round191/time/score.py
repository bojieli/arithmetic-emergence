from run import *
import cmath
target,gap,neighbor=reference()
levels=[abs(cmath.exp(1j*k*math.tau/5)+cmath.exp(.181j))for k in range(5)]
def decide(z):
 q=min(range(5),key=lambda i:abs(z-levels[i]))
 return q if abs(z-levels[q])<.09 else 5
out=[]
print(target,gap,neighbor,'gate',gap*.45)
for D,m,jobs,raw in map(json.loads,gzip.open('data.gz')):
 rows=[]
 for r,job in zip(raw,jobs,strict=True):
  a,b,c,d=job[:4];assert len(r)%3==0
  want=(a*b-c*d)%5 if m<6 else 5
  times=[int(v)for v in r[:-3:3]]
  assert (797 in times)==(r[-3]<gap*.45)
  assert any(x!=797 for x in times)==(r[-2]<gap*.45)
  z=[decide(abs(complex(*r[k+1:k+3]))/(gain*.032*job[14]**2))for k in range(0,len(r)-3,3)]
  rows.append([times,z,want,r[-3],r[-2],r[-1]])
 assert len(rows)==(25 if m in [5,6]else 625)
 print(m,'only 797',sum(v[0]==[797]for v in rows),'only 797 & correct',sum(v[0]==[797] and v[1]==[v[2]]for v in rows),'other triggers',sum(sum(t!=797 for t in v[0])for v in rows),'numeric outputs',sum(sum(t!=5 for t in v[1])for v in rows),'max at,min other',max(v[3]for v in rows),min(v[4]for v in rows))
 print('miss',sum(not r[0]for r in rows),'repeat',sum(len(r[0])>1 for r in rows),'wrong numbers',sum(sum(t!=5 and t!=r[2] for t in r[1])for r in rows),'other ticks',sorted(set(t for r in rows for t in r[0]if t!=797))[:15])
 out.append([m,rows])
assert [x[0]for x in out]==[m for d,m in groups]
Path('results.json').write_text(json.dumps(out))
