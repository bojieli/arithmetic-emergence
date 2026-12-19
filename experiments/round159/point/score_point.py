import json,math
from pathlib import Path
exec(Path('../../round143/delivery/helpers.txt').read_text().split('data=json')[0])
baseline=json.load(open('../../round154/aperture/results.json'))
wide=json.load(open('../../round155/radius/results.json'))
out=[]
def add(k,d,L,values):
 print(k,d,L,*[round(1e6*x,3)for x in values])
 out.append([k,d,L,values])
for k in [.1]:
 add(k,8,120,[baseline[str(k)][0][300]-baseline[str(-k)][0][300]]+[w[3]for w in wide if w[0]==k and w[1]=='tracked'])
for d,L in [(16,120),(24,120),(32,120)]:
 base=Path("../../round156/scale") if d==16 else Path(".")
 assert (base/f"data{d}.json").is_file()
 rows=json.load(open(base/f"data{d}.json"))
 print("enclosure",d,*[min(r[300][i]for j,r in rows if j[11] in [-.1,.1,0])for i in [6,7]])
 def phase(k,b,i):
  r=next(r for j,r in rows if j[11]==k and j[3]==b)
  assert all(w[8]==w[66] for w in r)
  p=angle([w[:8]+[w[66+2*i]]for w in r])
  assert min(w[67+2*i]for w in r)>1e-6 and all(y>x for x,y in zip(p,p[1:]))
  return p
 for k in [.1]:
  vals=[]
  for i in range(6):
   ref=phase(0,-1,i)
   lag=lambda t:age(ref,phase(t,-1,i)[300])-age(ref,phase(t,4,i)[300])
   vals.append(lag(k)-lag(-k))
  add(k,d,L,vals)
json.dump(out,open('results.json','w'))
if len(out)==4:
 for i in range(6):
  a,b,h,c=[row[-1][i]for row in out]
  ratio=(a-b)/(b-c)
  if ratio>1:
   order=math.log2(ratio);limit=c+(c-b)/(ratio-1)
   print(i,order,limit*1e6,(limit+(a-limit)/3**order-h)*1e6)
  else:print(i,'unstable')
