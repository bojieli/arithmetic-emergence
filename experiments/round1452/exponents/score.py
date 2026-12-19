from pathlib import Path
import csv,math
root=Path('../../round1384/episodes')
ref={(float(r['dt']),float(r['h']),float(r['multiplier'])):r for r in csv.DictReader(open(root/'summary.csv'))}
grids={};checks=[]
for p in sorted((root/'results').glob('*/*.out')):
 n,T,d,h,i=map(float,p.stem.split('_'))
 assert n==25 and T==15000
 g=grids.setdefault((d,h),{})
 lines=p.read_text().splitlines()
 assert len(lines)==600
 for j,m in enumerate(((.99,.995,.9975,1.),(1.,1.0025,1.005,1.01))[int(i)]):
  a=[]
  for k,row in enumerate(lines[j::4]):
   *tags,v=map(float,row.split())
   assert tags==[25,100*(k+1),d,1,i,j] and v>0 and math.isfinite(v)
   a.append(v)
  if m in g:assert m==1 and a==g[m]
  g[m]=a
def slope(x,y,u,v):return math.log(v/u)/math.log(y/x)
def save(name,rows):
 if rows:
  with open(name,'w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
rows=[];pairs=[];flags=[];fine={}
for (d,h),g in sorted(grids.items()):
 if len(g)!=7 or not all((d,h,m) in ref for m in g):continue
 for m,a in g.items():
  r=ref[d,h,m]
  for key,z in [('early',max(a[:48])),('late',max(a[48:]))]:checks.append(abs(z/float(r[key])-1))
 for lo,hi in [(j,j+1) for j in range(150)]+[(0,48),(90,110),(115,135),(48,150)]:
  vals={m:max(a[lo:hi]) for m,a in g.items()}
  def calc(x,y):return slope(x,y,vals[x],vals[y])
  r=dict(dt=d,h=h,start=lo*100,end=hi*100,narrow=calc(.9975,1.0025),wide=calc(.995,1.005),upper=calc(1.005,1.01))
  rows.append(r)
  for k in ('narrow','wide','upper'):
   index=lo,hi,k
   if (d,h)==(.00625,.5):fine[index]=r[k]
   elif index in fine:
    a,b=fine[index],r[k]
    if a*b<0 or abs(a-b)>.1*max(1,abs(a)):flags.append(dict(**r,metric=k,reference=a))
  if hi-lo>1:
   prev=None
   for m in sorted(g):
    v=vals[m]
    pairs.append(dict(dt=d,h=h,start=lo*100,end=hi*100,m=m,value=v,time=100*(1+g[m].index(v,lo,hi)),ratio=v/vals[1.]/m**23,slope=None if prev is None else calc(prev,m)))
    prev=m
  if hi-lo>1 or hi in (1,17,100):print(*r.values())
assert max(checks,default=0)<1e-10
save('slopes.csv',rows);save('windows.csv',pairs)
with open('flags.csv','w') as f:
 w=csv.DictWriter(f,'dt h start end narrow wide upper metric reference'.split());w.writeheader();w.writerows(flags)
print(len(rows)//154,'of 4 grids',len(checks),'checks',max(checks,default=0),'flags',len(flags))
