from run import *
from reach import *
data={}
for j,a,b,peak in map(json.loads,open('data.jsonl')):
 tag,w,gam,h,off,pair=j
 data[tag,w,gam,h]=(a,b,peak)
assert len(data)==len(list(jobs()))
def onset(d,t):return next((i for i,v in enumerate(d)if abs(v)>t),None)
print('peak',max(p for a,b,p in data.values()))
out=[]
for (tag,w,gam,h),(a,b,p)in data.items():
 d=[x-y for x,y in zip(a,b)]
 bound=reach(w,'full'if gam else 'six')
 assert all(v==0 for v in d[:bound])
 if tag in ['none','pair']:assert not any(d)
 if tag=='translate':assert (a,b)==data['main',w,gam,h][:2]
 if tag=='main':
  expected=first(w,h,gam)
  if expected!=None:assert abs(expected-d[1])<1e-14
  t,coef=tangent(w)
  values=[onset(d,z)for z in [0,1e-12,1e-8]]
  out.append([w,gam,h,bound,t,coef,*values,d[bound],d[t],max(map(abs,d))])
  if h==1:print(w,gam,bound,t,*values,'%.5g %.5g %.5g'%(d[bound],d[t],max(map(abs,d))))
Path('summary.json').write_text(json.dumps(out))
