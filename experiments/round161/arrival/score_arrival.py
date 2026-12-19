import json,math
from pathlib import Path
exec(Path('../../round143/delivery/helpers.txt').read_text().split('data=json')[0])
def phase(r,i):
 start=angle(r[:51])[-1]-math.remainder(r[50][i]-r[50][8],math.tau)
 v=list(accumulate((-math.remainder(y[i]-x[i],math.tau)for x,y in zip(r[50:],r[51:])),initial=start))
 return v
old=json.load(open('../../round158/smooth/data.json'))
out=[]
for d in [8,16,24,32]:
 f=Path(f'data{d}.json')
 assert f.exists()
 raw=json.load(open(f))
 if d==8:
  for j,r in raw:
   t=next(t for a,t in old if a[:-1]==j)
   assert all(x[:72]==y[:72] and x[74:80]==y[74:80]for x,y in zip(r,t))
 for n in range(4):
  vals=[]
  for m in range(4):
   i=66+n*8+2*m
   tr={(a[11],a[3]):phase(r,i)for a,r in raw}
   ref=tr[0,-1]
   assert all(y>x for x,y in zip(ref,ref[1:]))
   shift=lambda k:age(ref,tr[k,-1][250])-age(ref,tr[k,4][250])
   vals.append(shift(.1)-shift(-.1))
  out.append([d,n,vals])
  print(d,n,*[round(x*1e6,3) for x in vals])
if len(out)==16:json.dump(out,open('results.json','w'))
