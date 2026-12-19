import math,json
from pathlib import Path
init=json.load(open('../../round170/reuse/results.json'))
hold=json.load(open('results.json'))
full=init[:25]+hold[:100]
controls=init[25:]+hold[100:]
assert len({(r['job'][0],r['job'][1],r['job'][3])for r in full})==125
assert len({r['job'][7]for r in full+controls})==165
for q in full+controls:
 a,b,_,v,mask,g,*_=q['job']
 assert q['want']==[(a*b)%5 if mask&3==3 and g else 5,(a*v)%5 if mask&9==9 and g else 5]
assert len(full)==125
for name,c,ids in [('clock',0,[0,2,3,4]),('mean',1,[0,1])]:
 print(name)
 for i in ids:
  valid=[r for r in full+controls if r['want'][int(i>0)]!=5]
  null=[r for r in controls if r['want'][int(i>0)]==5]
  data=[r['calls'][c][i]for r in valid]
  assert all(r['calls'][c][i][0]==r['want'][int(i>0)]for r in valid+null)
  margin=min(.5-abs(x[4]-round(x[4]))for x in data)
  print(i,len(valid),len(null),'margin',margin,'ratio',min(x[1]for x in data)/(1e-12 if c else 1.024e-9),'references',min(min(x[2:4])for x in data))
print('late enclosure',*[min(r['late'][i]for r in hold[:100])for i in range(4)])
for c,i in [(0,1),(1,3)]:
 fail=[r['job'][:4]for r in full if r['calls'][c][i][0]!=r['want'][1]]
 print(c,i,len(fail),sorted(set((r[1],r[3]) for r in fail)))
