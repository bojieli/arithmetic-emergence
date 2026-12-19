from pathlib import Path
import json
from score import *
def check():
 cases=load('cell.txt',4)
 assert len(cases)==16
 worst=0.
 for (n,r,s,j),(err,x,y)in cases.items():
  assert err<1e-9
  z=complex(*raw[0,r,n,128*n*n,s,j][:2])
  worst=max(worst,abs(z-complex(x,y)))
 assert worst<1e-9
 print('full cell max field, endpoint',max(z[0]for z in cases.values()),worst)
 for path,N in [('.',1080),('ellipse',200)]:
  p=Path(path)
  rows=json.loads((p/'results.json').read_text())
  assert len(rows)==N
  assert max(abs(y['drift'])for y in rows)<1e-8
  fixed=[y for y in rows if y['kind']==0 and y['B']==32768]
  assert max(y['phase']for y in fixed)<.04
  assert max(max(y['paired'],y['ratio'])for y in fixed)<.01
  corr=json.loads((p/'correction.json').read_text())
  slow=next(y for y in corr if y['kind']==0 and y['B']==32768)
  assert slow['after']<.1*slow['before'] and slow['improve']==slow['ncase']
  print(path,slow)
 for n in [1,2,4,8]:
  print('n, smallest sampled circle chord gap',n,min(v[3]for (k,r,m,l,j),v in pred.items()if k==0 and l==16384 and m==n))
 for k in [1,2]:
  assert max(abs(v[0])for (kind,r,n,l,j),v in pred.items()if kind==k)<1e-9
 assert max(abs(v[1])for v in pred.values())<1e-8
 assert max(abs(wrap(v[0]+pred[k,-r,n,l,j][0]))for (k,r,n,l,j),v in pred.items())<1e-9
if __name__=='__main__':check()
