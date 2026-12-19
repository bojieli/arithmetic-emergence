import json,math
from pathlib import Path
exec(Path('../../round143/delivery/helpers.txt').read_text().split('data=json')[0])
baseline=json.load(open('../../round154/aperture/results.json'))
wide=json.load(open('../../round155/radius/results.json'))
out=[]
def add(k,d,L,values):
 assert values[0]>0>values[-1]
 print(k,d,L,*[round(1e6*x,3)for x in values])
 out.append([k,d,L,values])
for k in [.05,.1]:
 add(k,8,120,[baseline[str(k)][0][300]-baseline[str(-k)][0][300]]+[w[3]for w in wide if w[0]==k and w[1]=='tracked'])
for d,L in [(8,180),(16,120)]:
 rows=json.load(open(f'data{d}.json'))
 def phase(k,b,i):
  r=next(r for j,r in rows if j[11]==k and j[3]==b)
  assert all(w[8]==w[66] for w in r)
  p=angle([w[:8]+[w[66+2*i]]for w in r])
  assert min(w[67+2*i]for w in r)>1e-6 and all(y>x for x,y in zip(p,p[1:]))
  return p
 for k in [.05,.1]:
  vals=[]
  for i in range(6):
   ref=phase(0,-1,i)
   lag=lambda t:age(ref,phase(t,-1,i)[300])-age(ref,phase(t,4,i)[300])
   vals.append(lag(k)-lag(-k))
  add(k,d,L,vals)
json.dump(out,open('results.json','w'))
