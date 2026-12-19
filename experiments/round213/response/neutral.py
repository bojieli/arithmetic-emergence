import math,json
from estimate import infer
sample={tuple(map(float,k.split())):list(map(float,row.split())) for k,row in zip(open('key.txt'),open('records.txt'))}
for row in open('neutral.txt'):
 L,amp,half,*u=map(float,row.split())
 result=infer(u,True)
 reference=sample.get((L,3,0,0,amp)) if not half else None
 err=None
 if reference is not None:
  err=max(abs(x-y) for x,y in zip(reference,u))
  assert err<1e-11
 if L==80 and amp==0 and not half:
  assert max(abs(v-w) for v,w in zip(result['slopes'],infer(reference)['slopes']))<1e-9
 print(L,amp,half,err,result['decision'],*result['slopes'])
