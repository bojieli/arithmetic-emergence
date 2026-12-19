from pathlib import Path
import subprocess as sp,tempfile,json,math,cmath
from collections import defaultdict
with tempfile.TemporaryDirectory() as d:
 exe=d+'/phase'
 sp.run(['c++','-O3','-std=c++17','phase.cpp','-o',exe],check=True)
 data=defaultdict(list)
 for l in sp.check_output([exe],text=True).splitlines():
  p,a,b,j,t,x=l.split()
  data[int(p),int(a),int(b),int(j)].append(float(x))
out=[]
for p in [5,7,6]:
 P=range(p);w=[cmath.exp(2j*math.pi*j/p) for j in P]
 for connected in [True,False]:
  coef={}
  for a in P:
   for b in P:
    arr=[0j]*600
    for j in P:
     f=data[p,a,b,j]
     if connected:f=[q-u-v+y for q,u,v,y in zip(f,data[p,a,-1,j],data[p,-1,b,0],data[p,-1,-1,0])]
     for i,x in enumerate(f):arr[i]+=x*w[j].conjugate()/p
    coef[a,b]=arr
  stats=[]
  for start,end in [(0,1),(1,60),(60,300),(300,600)]:
   t=dict(start=start+1,end=end,naive=0,doubled=0,unique=0,abstain=0,total=p*p*(end-start),minmag=1e9,maxdefect=0,worstphase=0,negative=0)
   for (a,b),f in coef.items():
    for i in range(start,end):
     v=f[i];m=abs(v);t['minmag']=min(t['minmag'],m)
     ex=coef[a,0][i]*w[a*b%p]
     t['maxdefect']=max(t['maxdefect'],abs(v-ex))
     if m<=1e-12:t['abstain']+=1;continue
     z=v/m
     def classify(z):return round(cmath.phase(z)*p/(2*math.pi))%p
     k=classify(z*z)
     t['naive']+=classify(z)==a*b%p
     t['doubled']+=k==2*a*b%p
     t['unique']+=p%2==1 and k*((p+1)//2)%p==a*b%p
     t['worstphase']=max(t['worstphase'],abs(cmath.phase(z*z/w[2*a*b%p])))
     t['negative']+=coef[a,0][i].real<0
   stats.append(t)
  out.append(dict(p=p,connected=connected,windows=stats))
  print(p,connected,[(s['naive'],s['doubled'],s['abstain'],s['total'],'%.1g'%s['maxdefect']) for s in stats])
Path('results.json').write_text(json.dumps(out,indent=1))
