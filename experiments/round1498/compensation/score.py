from pathlib import Path
import csv,json,math
def group(z,width):
 n=width//100
 return [[math.fsum(v) for v in zip(*z[i:i+n])] for i in range(0,len(z),n)]
def stats(z):
 s=math.fsum(abs(x)+abs(y) for x,y,_ in z)
 t=math.fsum(abs(x+y) for x,y,_ in z)
 net=math.fsum(x+y for x,y,_ in z)
 u=abs(net)
 assert s+1e-13>=t and t+1e-13>=u
 return s,t,net,(s-t)/(s-u) if s>u else None
refs={(float(r['beta']),float(r['h']),float(r['dt'])):r for r in csv.DictReader(open('../../round1430/mean/summary.csv')) if r['label']=='excess'}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k not in refs:continue
 assert k not in seen
 seen.add(k)
 r=refs[k]
 a,b=json.loads(f.read_text())
 assert len(a)==len(b)==300
 checks.extend(abs(math.fsum(v)-float(r[j])) for v,j in zip(zip(*a),['inside','outside','flux']))
 for width in [100,300,600,1200]:
  x,y=group(a,width),group(b,width)
  s,t,net,c=stats(x)
  s2,t2,net2,c2=stats(y)
  delta=math.fsum(abs(i-u)+abs(j-v) for (i,j,_),(u,v,_) in zip(x,y))/s
  diff=abs(c-c2) if c!=None and c2!=None else None
  late=math.fsum(i+j for i,j,_ in x[-6000//width:])
  flag=diff==None or diff>.01 or delta>.01
  rows.append(dict(beta=k[0],h=h,dt=d,width=width,net=net,S=s,T=t,simultaneous=c,late=late,lateFraction=abs(late/net) if net else None,delta=delta,diff=diff,flag=flag,parent=r['flag']=='True' or r['parentFlag']=='True'))
assert max(checks,default=0)<1e-9
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged',sum(r['flag'] or r['parent'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=lambda x:(x['beta'],x['dt'],x['h'],x['width'])):
  if r['width']==1200 or r['beta']==.5:print(*[r[k] for k in ['beta','h','dt','width','simultaneous','lateFraction','flag','parent']])
