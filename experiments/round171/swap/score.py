from pathlib import Path
import math,gzip,json,cmath
exec(Path('../../round170/reuse/score.py').read_text().split('import cmath')[1].split('def record')[0])
records={}
for line in gzip.open('data.gz'):
 job,r=json.loads(line);a,k,v,h=job
 records[tuple(job)]=r
 assert len(r)==132 and abs(r[34][0]-29.4)<1e-8
 if h>0:
  orig=records[a,a,v,-1]
  assert r[:35]==orig[:35]
  if a==k:assert r==orig
assert len(records)==34
def values(row,ch):return complex(*row[18+2*ch:20+2*ch])
out=[]
for t in [374,385]:
 for h in [-1,1,4,8]:
  for ch in [0,1]:
   tallies=[0]*4;dr=[];db=[]
   for (a,k,v,x),r in records.items():
    if h!=x or (k==a and h>0):continue
    idx=t-259
    assert abs(r[idx][0]-.1*t)<1e-8
    label=read(r[idx],1,ch)[0]
    first=read(r[34],0,ch)[0]
    obs=values(r[idx],ch);o=records[a,a,v,-1][idx];d=records[4-a,4-a,v,-1][idx]
    diff=lambda j:abs(values(r[idx],j)-values(o,j))/abs(values(d,j)-values(o,j)) if values(d,j)!=values(o,j)else None
    ratio=diff(ch)
    da=diff(2);delta_b=abs(values(r[idx],3)-values(o,3))/abs(values(o,3))
    dr.append(ratio);db.append(delta_b)
    cat=0 if label==a*v%5 else 1 if label==(4-a)*v%5 else 2 if label==5 else 3
    tallies[cat]+=1
    out.append([t,h,ch,a,v,first,label,ratio,da,delta_b,read(r[idx],1,ch)[1:]])
   print(t,h,ch,*tallies,'movement',round(min(dr),3),round(max(dr),3),'Bmax',round(max(db),6))
print('first errors',sum(z[5]!=2*z[3]%5 for z in out if z[0]==374 and z[1]==-1))
json.dump(out,open('results.json','w'))
