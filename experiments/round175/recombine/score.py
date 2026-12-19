from pathlib import Path
import math,json,gzip,cmath
exec(Path('../../round170/reuse/score.py').read_text().split('import cmath')[1].split('def record')[0])
data={}
for line in gzip.open('data.gz'):
 j,r,n=json.loads(line)
 data[tuple(j)]=r,n
assert len(data)==42
for (a,k,q,m),(r,n)in data.items():
 orig=data[a,a,q,-1][0]
 assert r[:35]==orig[:35]
 if a==k:assert r==orig
 if m==7:
  donor=data[k,k,q,-1][0]
  assert all(abs(x-y)<1e-9 for row,t in zip(r[35:],donor[35:])for x,y in zip(row,t))
def val(row,i):
 return complex(*row[18+i*2:20+i*2])
out=[]
for m in [-1,2,4,5,7]:
 for tick,ch in [(374,1),(385,0),(374,0),(385,1)]:
  block=[]
  for (a,k,q,mask),(r,n) in data.items():
   if m!=mask or (a==k and m!=-1):continue
   i=tick-259
   ax=k if m in (2,7)else a
   right=k if m in (4,5,7)else a
   v=q*pow(right,-1,5)%5
   want=ax*v%5
   if m in [2,4,5]:assert want!=q
   target=data[ax,ax,want,-1][0][i]
   rec=data[a,a,q,-1][0][i];row=r[i]
   assert abs(row[0]-.1*tick)<1e-9
   delta=lambda p:abs(val(row,p)-val(target,p))/abs(val(target,p))
   frozen=row.copy();frozen[22:26]=rec[22:26]
   block.append([a,q,want,read(row,1,ch)[0],read(target,1,ch)[0],read(frozen,1,ch)[0],delta(ch),delta(2),delta(3),math.remainder(read(row,1,ch)[4]-2*want,5),*[n[h+1]/n[h]for h in (0,2)if n]])
  print(m,tick,ch,'matches',*[sum(x[i]==x[2]for x in block)for i in (3,4,5)],'errors',*[round(max(x[i]for x in block),7)for i in (6,7,8)])
  out.append([m,tick,ch,block])
json.dump(out,open('results.json','w'))
for m,t,ch,block in out:
 if (t,ch)in [(374,1),(385,0)]:
  print('residual',m,t,max(abs(v[9]) for v in block),*[(min(v[h]for v in block),max(v[h]for v in block)) for h in range(10,len(block[0]))])
