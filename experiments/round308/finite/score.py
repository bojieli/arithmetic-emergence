import itertools,math,sys,json
from check import load,times,r,D,g,Path
from assess import rad,V,norm
def signed(y,v):
 return math.sqrt(max(0,2-2*abs(sum(x*a for x,a in zip(y,v)))/norm(y)))
def normvec(v):return [x/norm(v) for x in v]
def compare(data,label,bank):
 target=label==r['ref']
 query=lambda y:min(signed(y,v) for v in bank)
 q=[v[2] for v in data]
 d=query(q)
 smooth=min(signed(q,v) for v in V)
 # Search for explicit counterexamples under jitter.
 if target:
  best=max((query([a[i] for a,i in zip(data,idx)]),idx) for idx in [(0,)*8,(4,)*8,(4,0)*4,(0,4)*4,(0,2,4,2)*2,(4,2,0,2)*2])
 else:
  best=(d,(2,)*8)
  for v in bank:
   # Piecewise nearest observations to a signed multiple b of template v.
   cuts=[]
   for x,values in zip(v,data):
    if x==0:continue
    w=sorted(values)
    cuts.extend((a+b)/(2*x) for a,b in zip(w,w[1:]))
   cuts.sort()
   for b in [cuts[0]-1,cuts[-1]+1]+[(a+c)*.5 for a,c in zip(cuts,cuts[1:])]:
    idx=tuple(min(range(5),key=lambda i:abs(z[i]-b*x)) for z,x in zip(data,v))
    dd=signed([z[i] for z,i in zip(data,idx)],v)
    best=min(best,(dd,idx))
  best=(query([z[i] for z,i in zip(data,best[1])]),best[1])
 return dict(distance=d,smooth=smooth,jitter=best[0],ticks=[i-2 for i in best[1]],fail=(d<=rad)!=target,fail_smooth=(smooth<=rad)!=target,fail_skew=(best[0]<=rad)!=target)
def run(key):
 f=g[key.replace('-','/')]
 bank=[normvec(v) for v in f['bank'].values()]
 z=load(key)
 rows={};effects={}
 for tag in f['selected']:
  for A in (0.,.01,-.01,.1,-.1):
   data=[[z[tag,A,t,s] for s in range(-2,3)] for t in times]
   rows[f'{tag}/{A}']=compare(data,tag,bank)
  for A in (.01,.1):
   limits={q:0. for q in ('odd','even')}
   for t in times:
    for s in range(-2,3):
     a=z[tag,A,t,s];b=z[tag,-A,t,s];c=z[tag,0.,t,s]
     limits['odd']=max(limits['odd'],abs(.5*(a+b)-c))
     limits['even']=max(limits['even'],abs(.5*(a-b)))
   effects[f'{tag}/{A}']=limits
 print(key,'fail counts',*[sum(v[p] for v in rows.values()) for p in ('fail','fail_smooth','fail_skew')])
 print(key,'observed negatives',[(tag,v['jitter'],v['ticks']) for tag,v in rows.items() if v['fail_skew'] and tag.endswith('/0.01')])
 print(key,'max effects',[[max(row[q] for tag,row in effects.items() if tag.endswith('/'+A)) for q in ('odd','even')] for A in ('0.01','0.1')])
 Path(key+'.json').write_text(json.dumps(dict(rows=rows,effects=effects),indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or [k.replace('/','-') for k in g]:run(key)
