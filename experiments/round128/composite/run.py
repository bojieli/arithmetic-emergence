import json,math
from pathlib import Path
s=Path('../../round125/dilute/radial.py').read_text().split(' def inertia')[0]
s=s.replace('def solve(N,p,h,lo=-10,hi=9):','def solve(N,h,coupling,init=None,p=5,lo=-10,hi=9):')
s=s.replace(' def dot',' if init is not None:a,b,mu=init\n def dot')
for old,new in [('y+mu','coupling*y+mu'),('B=-x*v','B=-coupling*x*v'),('beta*y**p-x*x','beta*y**p-coupling*x*x'),('f,h,err','N,h,err')]:
 assert old in s
 s=s.replace(old,new)
s+='''
 return (a,b,mu),dict(E=K+H+V-coupling*Q,mu=mu,rms=sqrt(dot(a,[v*v*x for v,x in zip(r,a)])),peak=b[0],mass=dot(a,a),res=err,steps=it)
'''
exec(s)
def advance(N,h,old,init,new):
 try:return solve(N,h,new,init)
 except ValueError:
  if new-old<1e-5:raise
  middle=(old+new)/2
  v,_=advance(N,h,old,init,middle)
  return advance(N,h,middle,v,new)
rows=[]
for h in (.02,.01):
 for N in (0,.0625,.125,.25,.5,1):
  state,rest=solve(N,h,1)
  last=1
  for v in (0,.2,.4,.6,.68):
   g=1/math.sqrt(1-v*v);j=g*g
   state,m=advance(N,h,last,state,j);last=j
   # Alternative normalization of the field and width. Vary the sextic strength directly.
   seed=None;ne=N*j**(4/3)
   for i in range(1,max(1,math.ceil((ne-1)*5))+1):
    t=min(ne,1+i/5);seed,reference=solve(t,h,1,seed)
   _,control=solve(N,h,1.)
   comp={key:m[key]/reference[key]/j**power-1 for key,power in [('mu',4),('rms',-2),('E',4),('peak',3)]}
   scale=m['mu']/rest['mu']/g
   row=dict(h=h,N=N,v=v,g=g,measured=scale,control=control['mu']/rest['mu']/g,dilute=g**7,radius=m['rms']/rest['rms'],similarity=comp,rest=rest,moving=m)
   rows.append(row)
   print(h,N,v,scale,g**7,row['radius'],max(map(abs,comp.values())),flush=True)
Path('results.json').write_text(json.dumps(rows,indent=2))
