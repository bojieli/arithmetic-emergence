from pathlib import Path
import math,gzip,json,cmath
exec(Path('../../round170/reuse/score.py').read_text().split('import cmath')[1].split('def record')[0])
def load(file):
 data={}
 for line in gzip.open(file):
  job,r=json.loads(line);assert len(r)==132
  data[tuple(job)]=r
 return data
records=load('data.gz')
old=load('../../round171/swap/data.gz')
assert len(records)==42
for (a,k,v,m),r in records.items():
 base=old[a,a,v,-1]
 assert base[:35]==r[:35]
 if m==-1 or a==k: assert r==base
 elif m==7:
  donor=old[k,k,v,-1]
  assert all(abs(x-y)<1e-9 for row,t in zip(r[35:],donor[35:])for x,y in zip(row,t))
def value(row,ch):return complex(*row[18+2*ch:20+2*ch])
out=[]
for t in [374,385]:
 idx=t-259
 for mask in [2,5,4,7]:
  for ch in [0,1]:
   scores=[];fixed=[];raw=[];charge=[]
   for (a,k,v,m),r in records.items():
    if mask!=m or a==k:continue
    base=old[a,a,v,-1];donor=old[k,k,v,-1]
    row=r[idx]; orig=base[idx];other=donor[idx]
    adjusted=row.copy();adjusted[22:26]=orig[22:26]
    classify=lambda y:'-' if y==5 else 'R'if y==a*v%5 else 'D'if y==k*v%5 else '?'
    lab=lambda x:classify(read(x,1,ch)[0])
    scores.append(lab(row));fixed.append(lab(adjusted))
    ratio=(value(row,ch)-value(orig,ch))/(value(other,ch)-value(orig,ch))
    raw.append(ratio)
    src=donor if mask&4 else base
    charge.append(max(abs(x[2]/y[2]-1) for x,y in zip(r[35:],src[35:])))
    out.append([t,m,ch,a,k,v,scores[-1],fixed[-1],ratio.real,ratio.imag,charge[-1]])
   print(t,mask,ch,''.join(scores),''.join(fixed),*[round(max(abs(x-b)for x in raw),7)for b in [0,1]],max(charge))
Path('results.json').write_text(json.dumps(out))
