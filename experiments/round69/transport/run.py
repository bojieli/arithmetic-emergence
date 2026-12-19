from pathlib import Path
import math,json,statistics
from itertools import islice
data={}
for line in Path('samples.txt').open():
 v,k,m,a,t,c,w,conc,E,J,V,H,le,lv,lh=map(float,line.split())
 r=data.setdefault((v,k,m,a),[])
 assert t==5*(len(r)+1)
 r.append(dict(t=t,c=c,w=w,conc=conc,E=E,J=J,V=V,H=H,le=le,lv=lv,lh=lh))
assert len(data)==54 and all(len(r)==120 for r in data.values())
err=[]
for path,kind,start in [('round66/mesh',0,180000),('round67/transfer',0,0),('round68/matched',1,0)]:
 with Path('../../'+path+'/samples.txt').open() as f:
  for line in islice(f,start,None):
   v,u,N,m,t,a,b,o,c,x,y,tot,local,fixed,mirror=map(float,line.split())
   key=(v,kind,m,a)
   if key not in data or b!=1 or t%5!=0 or m==5:continue
   r=data[key][int(t)//5-1]
   err.append(max(abs(r['H']-tot)/tot,abs(r['lh']-local)/local))
print('overlap',len(err),max(err))
assert len(err)==3600 and max(err)<1e-6
out=[]
for (v,k,m,a),rows in data.items():
 def avg(f):return statistics.mean(map(f,rows))
 def minimum(f):return min(map(f,rows[47:60]))
 vel=avg(lambda r:r['J']/r['E'])
 slope=sum((i-59.5)*x['w'] for i,x in enumerate(rows))/sum((i-59.5)**2 for i in range(120))
 drift=max(abs(x['E']/rows[0]['E']-1) for x in rows)
 d=dict(v=v,kind=k,mode=m,a=a,speed=slope,flux=vel,drift=drift,energy=avg(lambda r:r['E']),mass=minimum(lambda r:r['le']/r['E']),variance=minimum(lambda r:r['lv']/r['V']) if m!=5 else None,harmonic=minimum(lambda r:r['lh']/r['H']) if m!=5 else None,coherence=min(r['conc'] for r in rows))
 out.append(d)
 if a==2:print(v,k,m,*[round(x,5) if x!=None else '-' for x in list(d.values())[4:]])
Path('results.json').write_text(json.dumps(dict(overlap=len(err),max_relative=max(err),rows=out),indent=1))
