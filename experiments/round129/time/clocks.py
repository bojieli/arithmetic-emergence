from symbol import *
import json
from pathlib import Path
def solve(d,s,F,b,law,ratio):
 target=c(d)*ratio
 def energy(p):return dispersion(d,s,p,F,b,law)
 if ratio==0:p=0
 else:
  low=0.;high=.02;cap=min(4.,1.7*d)
  while energy(high)[1]<target:
   if high>=cap:return None
   low=high;high=min(1.04*high,cap)
  for j in range(46):
   mid=(low+high)/2
   if energy(mid)[1]<target:low=mid
   else:high=mid
  p=(low+high)/2
 om,v,_,dF=energy(p)
 return p,om-target*p,dF
rows=[]
for d in [1,2,4,8,16,32,64,128,256,1024]:
 for r in [0,.5,.68,.9]:
  for s in ('nx','r2','r1'):
   vac=solve(d,s,0,0,'blend',r)
   for law in ('blend','full'):
    for b in ([0,1]if s=='nx'else[1]):
     for key in ['0','.01','-.01','.03','.1','root']:
      F=.01*sqrt(d)if key=='root'else float(key)
      val=solve(d,s,F,b,law,r)
      row=dict(d=d,r=r,s=s,law=law,b=b,key=key,F=F,ok=bool(vac and val))
      if row['ok']:
       p0,rest0,_=vac;p,rest,dr=val
       ratio=rest/rest0
       a=massratio(F)
       pred=a if law=='blend'else sqrt((a*a-r*r)/(1-r*r))
       vel=dispersion(d,s,p0,F,b,law)[1]/c(d)
       expected=r/sqrt(a*a*(1-r*r)+r*r) if law=='blend'else a*r
       row.update(p=p,unbiased=p0,rate=rest,vac=rest0,ratio=ratio,target=pred,error=ratio-pred,slope=-dr/rest0/(gamma*R0),velocity=vel,velocity_error=vel-expected)
      rows.append(row)
Path('clocks.json').write_text(json.dumps(rows,separators=(',',':')))
for d in [1,2,4,8,16,32,64,128,256,1024]:
 for law in ['blend','full']:
  a=[x for x in rows if x['d']==d and x['law']==law and x['key']=='.01'and x['b']==1]
  print(d,law,sum(v['ok']for v in a),*[max(abs(v[k])for v in a if v['ok'])for k in ['error','velocity_error']])
