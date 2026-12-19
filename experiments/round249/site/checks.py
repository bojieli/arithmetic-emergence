import json
from signals import *
bank,H,_=matrix()
pred=[json.loads(x)for x in open('predictions.jsonl')]
assert len(pred)==360
for k,v,p,y in zip(rows('key.txt'),rows('record.txt'),pred,rows('pickup.txt')):
 d,r,w,b,x=map(int,k)
 inside=w in W and (not x or w%r==0)
 assert p['accepted']==([d,r,w,b] if inside else None)
 assert abs(p['nominal']-d)<1e-10
 if inside:
  assert p['forecast']<1e-12
  assert distance(v,bank[d,r,w,b],0,120)<1e-12
  assert distance(y,H[d,r,w,b],0,120)<1e-12
  assert distance(y[121:],bank[d,1,w,b],0,120)<1e-12
slopes=json.load(open('slopes.json'))
assert len(slopes)==216
assert sum(s[2]==k[0] for k,s in slopes)==20
assert sum(s[2] is None for k,s in slopes)==161
print('R249 checks passed')
