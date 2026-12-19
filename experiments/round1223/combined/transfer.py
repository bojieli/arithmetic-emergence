"""Post-hoc apply dispersion.py to archived five-label results."""
import dispersion as d, numpy as np,csv
d.mc=np.sqrt((1-np.cos(4*np.pi/5))/4)
out=[]
for r in (.8,1.25):
 z=np.load('../../round1221/memory/'+str(d.name(.125,.0625,r,0)))['q']
 for t in (200,216,224,232,240,248,256):
  p,e=d.calc(t,r,.125)
  v=z[t*4]
  out.append(dict(r=r,t=t,ideal=32*d.area(r),center=p,measured=v[16],diff=v[16]-p,ret=e,actual=v[17],gap=v[17]-e))
with open('transfer.csv','w') as f:
 wr=csv.DictWriter(f,fieldnames=out[0]);wr.writeheader();wr.writerows(out)
