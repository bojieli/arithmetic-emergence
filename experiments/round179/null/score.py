from run import *
from pathlib import Path
xs=[json.loads(row)for row in gzip.open('data.gz')]
assert len(xs)==30
out=[]
for i,(a,b,seed,m,g,q,start,branches)in enumerate(xs):
 assert cases[i]==(a,b,m,g,q)
 (v,on),(blank,off)=branches
 assert v==(a+2)%5 and blank==-1
 want=[q*a*b%5 if m==3 and g else 5,q*a*v%5 if m&1 and g else 5,5]
 actual=[[read(start[34],0,ch)[0],read(on[39],1,ch)[0],read(off[39],1,ch)[0]]for ch in range(2)]
 out.append([want,actual])
 if i%5==4:
  for ch in range(2):
   print(m,g,q,ch,'correct,miss,spurious,wrong',[(sum(x[t]==y[ch][t]for x,y in out[-5:]),sum(x[t]!=5==y[ch][t]for x,y in out[-5:]),sum(x[t]==5!=y[ch][t]for x,y in out[-5:]),sum(x[t]!=y[ch][t] and max(x[t],y[ch][t])<5 for x,y in out[-5:]))for t in range(3)])
Path('results.json').write_text(json.dumps(out))
