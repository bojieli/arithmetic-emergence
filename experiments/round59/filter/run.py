import cmath,math,json
from pathlib import Path
def decode(z):
 if abs(z)<=1e-24:return None
 return (round(5*cmath.phase(z)/(2*math.pi))*3)%5
def trial(m,blank):
 data={}
 for line in Path('../volume',str(m)+'.txt').read_text().splitlines():
  r=line.split();a,b,t=map(int,r[2:5])
  if int(r[1])==blank:data.setdefault(t,[]).append((complex(*map(float,r[-2:])),a*b%5))
 assert len(data)==9 and all(len(u)==25 for u in data.values())
 out=[]
 for t in sorted(data):
  prior=data.get(t-15,[(0,None)]*25)
  row=dict(m=m,blank=blank,t=t/5,direct=0,filtered=0,changed=0,old=0,total=0)
  for i,(x,k) in enumerate(data[t]):
   row['direct']+=decode(x*x)==k
   row['filtered']+=decode(x*x+prior[i][0]**2)==k
   for y,h in prior:
    if h==k or h==None:continue
    d=decode(x*x+y*y)
    row['total']+=1;row['changed']+=d==k;row['old']+=d==h
  out.append(row)
 print(m,blank,*[sum(k[a] for k in out) for a in ['direct','filtered','changed','old','total']])
 return out
if __name__=='__main__':
 out=[trial(m,k) for m in [150,200] for k in [0,1]]
 Path('results.json').write_text(json.dumps(out,indent=2))
