from blind import *
import math
from statistics import median
# Compare the spectral traces to separate real-space trajectories on the double cover.
with tempfile.TemporaryDirectory()as t:
 exe=build(t)
 spec=subprocess.check_output([exe,'library'],input=config(range(30,71,2)),text=True).splitlines()
 free=t+'/direct'
 subprocess.run(['c++','-std=c++17','-O3','single.cpp','-o',free],check=True)
 real=subprocess.check_output([free],text=True).splitlines()
 err=0
 for j,v in enumerate(spec):
  W=30+2*(j//2);q=j%2
  y=list(map(float,real[(W-10)//2].split()))[q::2]
  err=max(err,max(abs(x-z)for x,z in zip(map(float,v.split()),y,strict=True)))
 print('spectral absolute error, W=30..70, 5922 values',err);assert err<1e-12
 # The arbitrary global scale follows by multiplying the force by 1/4 and doubling Δ.
 src=simcode().replace('dt=stepSize','dt=2*stepSize').replace('dt*(n?.5+.5:.5)','dt*.25*(n?.5+.5:.5)')
 assert 'dt*.25*' in src
 alt=t+'/alt'
 subprocess.run(['c++','-std=c++17','-I.','-O3','-x','c++','-','-o',alt],input=src,text=True,check=True)
 jobs=json.load(open('key.json'));raw=json.load(open('traces.json'))
 chosen=[i for i,j in enumerate(jobs)if j[0]==0 and j[1]in (30,54,70,90)]
 args=''.join(' '.join(map(str,jobs[i][1:6]))+'\n'for i in chosen)
 rows=subprocess.check_output([alt],input=args,text=True).splitlines()
 print('joint force-time rescaling',len(rows),sum(list(map(float,line.split()))[:-1]==raw[i]for line,i in zip(rows,chosen,strict=True)))
 assert all(list(map(float,line.split()))[:-1]==raw[i]for line,i in zip(rows,chosen))
# Differential sensitivity of the initial moments.
r=1+.04*(.2*math.log(84.79318771573914)-.8)
T=[];observed=[];predicted=[];index={}
for j,l in zip(jobs,Path('blind.txt').read_text().splitlines()):
 batch,w,q,h,k,dt,sd,_=j
 if batch==0:continue
 index[w,q,sd]=list(map(float,l.split()))[7:9]
for (w,q,sd),v in index.items():
 if sd!=0:continue
 k,dt=v
 u=k/(64*(1+k));s=64*(1+k)*dt**2;H=6*s;M=s*s*(6*u*u+8*(1-u)**2)
 H1=-2*r;M1=2*r*(-1-1/r+H1)-2*H*H1
 uk=(M1/s**2-2*M/s**3*(H1/6))/(28*u-16)
 vk=2*r/s**2/(28*u-16)
 a=64/(1-64*u)**2
 gk=(a*uk,a*vk)
 gd=(dt*.5*(H1/H-a*uk/(1+k)),dt*.5*(-a*vk/(1+k)))
 T.append([math.hypot(*gk),math.hypot(*gd)])
for i in range(2):
 print('K,delta'[0 if not i else 2:1 if not i else None], 'median gain normalized',median(a[i]for a in T))
 for sd in [1e-12,1e-10]:
  exp=math.hypot(*(a[i]*sd/.001 for a in T))/math.sqrt(len(T))
  obs=math.hypot(*(index[w,q,sd][i]-v[i]for (w,q,s),v in index.items()if s==0))/math.sqrt(len(T))
  print(sd,'predicted, observed RMS',exp,obs)
out=json.load(open('results.json'))
for (batch,sd,tag,group),rows in out:
 if tag=='newton'and group=='outside':
  print(batch,sd,'smallest outside residual',min((x[6],x[0],x[1])for x in rows))
