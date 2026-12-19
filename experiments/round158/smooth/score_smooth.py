import json,math
from pathlib import Path
exec(Path('../../round143/delivery/helpers.txt').read_text().split('data=json')[0])
archive=json.load(open('../../round154/aperture/data.json'))
raw=json.load(open('data.json'))
for j,r in raw:
 assert [x[:66]for x in r]==next([x[:66]for x in t]for a,t in archive if a==j)
def phase(r,i):
 start=angle(r[:51])[-1]-math.remainder(r[50][i]-r[50][8],math.tau)
 v=list(accumulate((-math.remainder(y[i]-x[i],math.tau)for x,y in zip(r[50:],r[51:])),initial=start))
 return v
out=[]
for j,rad in enumerate(["track_flat","track_cos","fixed_flat","fixed_cos"]):
 for mode in range(4):
  i=66+8*j+2*mode
  traces={(a[11],a[3]):phase(r,i)for a,r in raw}
  ref=traces[0,-1]
  slope=min(y-x for x,y in zip(ref,ref[1:]))
  mag=min(w[i+1]for a,r in raw for w in r[50:])
  if slope<=0:
   print(rad,mode,'unusable',slope);continue
  def lag(k,t):
   return age(ref,traces[k,-1][t-50])-age(ref,traces[k,4][t-50])
  vals=[[lag(k,t)-lag(-k,t)for t in [280,300,320,340]]for k in [.05,.1]]
  out.append([rad,mode,slope,mag,vals])
  print(rad,mode,round(slope,4),round(mag,6),*[round(1e6*x[1],2)for x in vals])
json.dump(out,open('results.json','w'))
