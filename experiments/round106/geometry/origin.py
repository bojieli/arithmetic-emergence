from analysis import *
from random import Random
from origincases import geometry
def W(t):return -log1p(-1/(t*t))
def rate(t):return W(t)/W(t+1)
def estimate(y):
 if min(y)<=0:return None
 a=log((y[0]/y[1])*(y[2]/y[1]));b=log((y[1]/y[2])*(y[3]/y[2]))
 if min(a,b)<=0:return None
 lo,hi=1.01,20.
 if not rate(hi)<=a/b<=rate(lo):return None
 for _ in range(42):
  x=(lo+hi)/2
  if rate(x)>a/b:lo=x
  else:hi=x
 return 1+2*a/W(x),120*(2-x)
if __name__=='__main__':
 H=read('origin.txt');clouds=json.loads(Path('clouds.json').read_text())
 rng=Random(106035);out=[]
 for g in geometry():
  k=g['name'];target=g['dim']-int(g['compact']);u=H[k];cs=[]
  for case in clouds[k]:
   y=weight(u,case['atoms']);v=estimate(y)
   scores=[]
   for e in [.0001,.001,.01]:
    ok=abstain=0
    for _ in range(16):
     w=estimate([a*rng.uniform(1-e,1+e) for a in y])
     if w is None:abstain+=1
     elif round(w[0])==target:ok+=1
    scores.append([ok,abstain])
   cs.append([case['center'],v,raw(y),scores])
  pc=[estimate(u[0,x]) for x in [-50,0,50]]
  sc=[estimate([a-b for a,b in zip(u[0,x],u[1,x])]) for x in [-50,0,50]]
  n4=sum(v is not None and round(v[0])==target for x,v,t,s in cs)
  n3=sum(round(t)==target for x,v,t,s in cs)
  scores=[[sum(v[3][i][j] for v in cs) for j in range(2)] for i in range(3)]
  out.append(dict(name=k,target=target,clouds=cs,point=pc,signed=sc,n4=n4,n3=n3,noise=scores))
 for tag in ['p','h','c','t']:
  rows=[r for r in out if r['name'][0]==tag]
  errs=[r['target']-v[0] for r in rows for x,v,t,s in r['clouds'] if v is not None]
  dist=[abs(v[1]-x) for r in rows for x,v,t,s in r['clouds'] if v is not None]
  print(tag,len(errs),sum(v['n4'] for v in rows),sum(v['n3'] for v in rows),summary(errs),summary(dist),[[sum(v['noise'][i][j] for v in rows) for j in range(2)] for i in range(3)])
 print('signed',out[0]['signed'])
 Path('origin.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
