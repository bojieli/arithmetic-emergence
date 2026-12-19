import math,cmath,json
from pathlib import Path
obs={}
for l in Path('samples.txt').read_text().splitlines():
 v=l.split();k=tuple(map(int,v[:6]));obs[k]=list(map(float,v[6:]))
assert len(obs)==17000
check=None
def dec(x,y):
 v=complex(x,y);return 3*round(5*cmath.phase(v*v)/(2*math.pi))%5 if abs(v)>1e-12 else None
out=[]
for radius in [8]:
 for both in range(4):
  for vel in (0,1):
   rows=[]
   for t in range(36,121):
    nonzero=hits=hits2=joint=joint2=bound=0;worst=1;mn=1e9
    for a in range(5):
     for b in range(5):
      k=radius,both,0,t,a,b
      x,y,z,l,f,m,dx,dy,dz,dl,df,dm=obs[k]
      blank=obs[radius,both,1,t,a,b]
      if vel:z+=dz;l+=dl;f+=df;m+=dm
      h=dec(x,y)==a*b%5
      h2=h if math.hypot(x,y)>=math.hypot(dx,dy) else dec(dx,dy)==a*b%5
      g=l>max(z/2,2*f,2*m,blank[3]+vel*blank[9])
      nonzero+=int(bool(a*b) and g and h);hits+=h;hits2+=h2;bound+=g;joint+=g and h;joint2+=g and h2
      worst=min(worst,l/z);mn=min(mn,l/(blank[3]+vel*blank[9]))
    rows.append(dict(t=t,nonzero=nonzero,decode=hits,better=hits2,spatial=bound,both=joint,alternate=joint2,minshare=worst,ratio=mn))
   out.append(dict(radius=radius,previous=both,velocity=vel,times=rows))
   print(radius,both,vel,*[sum(r[n]==25 for r in rows) for n in ('decode','spatial','both','alternate')],sum(r['both']==25 for r in rows[-25:]),min(round(r['minshare'],4) for r in rows))
Path('results.json').write_text(json.dumps(dict(overlap=check,runs=out),indent=1))
