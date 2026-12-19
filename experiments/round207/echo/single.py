from run import *
from reach import reach
from collections import defaultdict
with tempfile.TemporaryDirectory()as t:
 exe=t+'/single'
 subprocess.run(['c++','-O3','-std=c++17','single.cpp','-o',exe],check=True)
 raw=subprocess.check_output([exe],text=True).splitlines()
bank={}
for w,r in zip(range(10,71,2),raw,strict=True):
 v=list(map(float,r.split()))
 for q in [0,1]:bank[w,q]=v[q::2]
def decide(z,nt):
 values=[x/z[0]for x in z[1:nt+1]]
 scores=sorted((max(abs(x-y)for x,y in zip(values,v[1:])),k)for k,v in bank.items())
 a,b=scores[:2]
 return a[1]if a[0]!=b[0]else None,(b[0]-a[0])/2
data={};peak=0;out=[];counts=defaultdict(list)
for j,l,r,p in map(json.loads,open('one.jsonl')):
 tag,w,gam,h,off,pair=j;peak=max(peak,p)
 n=reach(w,'full'if gam else 'six')
 assert l[:n]==r[:n]
 if tag=='main':data[w]=(l,r)
 if tag=='pair':assert l==r
 if tag=='translate':assert data[w]==(l,r)
 for q,x in enumerate([l,r]):
  for nt in [70,140]:
   s,margin=decide(x,nt)
   counts[tag,nt].append((s==(w,q),s==None,margin))
   out.append([tag,w,q,nt,s,margin])
   if s!=(w,q) and tag=='main':print('failure',w,q,nt,s)
print('peak',peak)
for k,v in counts.items():print(k,len(v),sum(r[0]for r in v),sum(r[1]for r in v),min(r[2]for r in v))
Path('single.json').write_text(json.dumps(out,separators=(',',':')))
