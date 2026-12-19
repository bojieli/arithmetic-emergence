import math,csv,collections,statistics
from pathlib import Path
seeds={}
for line in open('seeds.txt'):
 s,k,x,y=map(float,line.split());seeds[int(s),int(k)]=complex(x,y)
def response(path):
 z=collections.defaultdict(list)
 for line in open(path):
  n,d,i,j,k,*v=map(float,line.split())
  z[int(n),d].append((int(i),int(j),int(k),[complex(x,y) for x,y in zip(v[::2],v[1::2])]))
 return z
lo,hi=map(response,['small.txt','large.txt'])
def peak(v):return max(map(abs,v))
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
rows=[];traces={}
rad=sum(.25*r*r*math.exp(-r*r/4900) for r in range(1,1699))
for f in sorted(Path('../../round1312/crossover/results').glob('*/*.out')):
 n,_,d,s=f.stem.split('_');n=int(n);s=int(s);d=float(d);K=n//2
 sig={}
 for l in f.read_text().splitlines():
  N,t,D,S,m,e,j,k,p,y,q=map(float,l.split())
  if m==2 and e==6:sig[j,k,t]=y,q
 den=math.sqrt(sum(abs(seeds[s,k])**2 for k in range(2,K)))
 u={k:seeds[s,k]/den for k in range(2,K)}
 def calc(table):
  out=[0.]*10
  for i,j,k,z in table[n,d]:
   v=u[i]*u[j]*u[k]
   for idx,c in enumerate(z):out[idx]+=(v*c).imag
  return out
 low,high=calc(lo),calc(hi)
 mass=lambda k:math.sqrt((5-math.sqrt(5))/16)*math.sin(math.pi*k/n)/math.sin(math.pi/n)
 for j in range(6,10):
  a=.009208151015845567*2**(-j);b=1e-6*4**(6-j)
  charge=rad*a*a*(mass(1)+sum(k*mass(k)*abs(u[k]*b)**2 for k in u))
  assert abs(charge/sig[j,1,100][1]-1)<1e-12
  data=[(sig[j,1,t][0]-sig[j,-1,t][0])*.5 for t in range(100,1001,100)]
  pred=[x*(a*b)**3/charge for x in high];alt=[x*(a*b)**3/charge for x in low]
  err=sub(pred,data)
  traces[n,d,s,j]=data,err
  rows.append(dict(n=n,dt=d,seed=s,j=j,relative=peak(err)/peak(data),cutoff=peak(sub(pred,alt))/peak(data)))
assert len(rows)==288
for r in rows:
 n,d,s,j=[r[k] for k in ['n','dt','seed','j']]
 a,b=traces[n,.0125,s,j];c,e=traces[n,.025,s,j]
 r['step']=peak(sub(a,c))/peak(a);r['residual']=peak(sub(b,e))/peak(a)
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for pilot in [False,True]:
 for n in [25,51,101]:
  for d in [.025,.0125]:
   a=[x for x in rows if (x['seed']==1)==pilot and x['n']==n and x['dt']==d]
   b=[x for x in a if x['j']==9]
   print('pilot',pilot,n,d,'medians',*[statistics.median(x['relative'] for x in a if x['j']==j) for j in range(6,10)],'j9 max error, cutoff, step residual',*[max(x[k] for x in b) for k in ['relative','cutoff','residual']])
print('falling adjacent',sum(y['relative']<x['relative'] for x,y in zip(rows,rows[1:]) if y['j']>6),'of 216')
