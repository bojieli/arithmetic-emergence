from certificate import certify
from pathlib import Path
import math,cmath,subprocess,tempfile,json
P=math.pi
delta=2*P/5
def generate():
 for L in [5,6,7,8,9,10,11,12,13,15,21,29,37,64,127,613,2111]:
  for a in range(5):
   for b in range(5):
    p=a*b%5
    if L<=13:
     trials=range(5*L)
    else:
     trials=range(3)
    for j in trials:
     # Per-case deterministic values in radians.
     x=(j+2*a+11*b+L)*math.sqrt(2)%(2*P)
     k=(a+2*b+j)%5
     yield 'axial',p,(L,a,b,j,0,4*x+k*delta,3*x+2*k*delta)
    if L not in [5,6,7,11,29,127]:continue
    for j in range(5):
     x=math.sqrt(3)*(1+a+2*b+j)
     for name,c,d in [('common',j*delta,j*delta),('counter',j*delta/5,2*j*delta/5)]:
      yield name,(p-2*j)%5,(L,a,b,j,0,4*x+c,3*x+d)
    for j in range(7):
     z=(j+1)*math.sqrt(7)
     x=(a+2*b+1)*math.sqrt(5)
     yield 'continuous',p,(L,a,b,j,0,4*x+z,3*x+z)
    for j in range(1,6):
     yield ['','reverse','share','flat','omit1','omit2'][j],None if j>=4 else -p%5 if j==1 else 0,(L,a,b,j,j,4*math.sqrt(11),3*math.sqrt(11))
 for L in range(5,131):
  for j in range(10):
   x=j*math.sqrt(7)
   for h in [4,5]:
    yield 'single',None,(L,2,3,j,h,4*x,3*x)
def run():
 records=list(generate())
 with tempfile.TemporaryDirectory() as d:
  c=d+'/checker'
  subprocess.run(['c++','-std=c++17','-O2','one.cpp','-o',c],check=True)
  src=''.join(' '.join(map(str,r[2]))+'\n' for r in records)
  rows=subprocess.check_output([c],input=src,text=True).splitlines()
 assert len(rows)==len(records)
 out={}
 for (name,t,case),line in zip(records,rows):
  data=list(map(float,line.split()))
  n,a,b,o,s,v,w=case
  for i,epsilon in enumerate(['0','+5e-7','-5e-7','+2e-6','-2e-6']):
   phase,u,vv=data[3*i:3*i+3]
   z=out.setdefault(name,{}).setdefault(epsilon,dict(n=0,passes=0,max_angle=0,magnitude=1,misleading=0))
   z['n']+=1
   z['magnitude']=min(z['magnitude'],u,vv)
   silent=min(u,vv)<.0001
   result=None if silent else min(range(5),key=lambda i:abs(cmath.exp(1j*phase)-cmath.exp(3j*i*delta)))
   if t==None:
    z['passes']+=result==None
    z['misleading']+=result!=None
    continue
   target=3*delta*t-((o+1)*math.sqrt(7) if name=='continuous' else 0.)
   ang=abs(cmath.phase(cmath.exp(1j*(phase-target))))
   z['passes']+=ang<P/5 and not silent
   z['max_angle']=max(ang,z['max_angle'])
   if name in ('counter','common','continuous'):z['misleading']+=result!=a*b%5
   elif result!=t:raise ValueError((result,t,name,case,phase,u,vv))
 for k,v in out.items():
  assert all(x['n']==x['passes'] for x in v.values())
  print(k,v['0'])
 return out
if __name__=='__main__':
 data={'certified':certify(),'observed':run()}
 Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
