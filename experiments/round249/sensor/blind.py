from formula import *
from pathlib import Path
import hashlib,json,random
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def odd_fit(h,z):
 x=[v**4 for v in h]
 y=[a/b for a,b in zip(z,h)]
 mx=sum(x)/len(x);my=sum(y)/len(y)
 slope=sum((u-mx)*(v-my)for u,v in zip(x,y))/sum((u-mx)**2 for u in x)
 offset=my-slope*mx
 return (1-offset)/(6*D)-1,slope
def solve(geo,m,t,H,E):
 x,y=columns(geo,m,t,H)
 X=dot(x,x);Y=dot(y,y)
 proj=dot(x,y)/X
 v=[b-proj*a for a,b in zip(x,y)]
 b=dot(v,E)/dot(v,v)
 a=dot(x,E)/X-b*proj
 if a<0:a,b=0,max(0,dot(y,E)/Y)
 elif b<0:a,b=max(0,dot(x,E)/X),0
 return hypot(*(a*c+b*d-e for c,d,e in zip(x,y,E))),m,t,a,b
def search(geo,m,hidden,h,E):
 def cost(t):return solve(geo,m,t,h,E)
 if not hidden:return cost(1.)
 best=min(cost(.8+i/100)for i in range(41))
 a,b=max(.8,best[2]-.01),min(1.2,best[2]+.01)
 u=(sqrt(5)-1)/2
 p,q=cost(b-u*(b-a)),cost(a+u*(b-a))
 for _ in range(58):
  if p<q:
   b=q[2];q=p;p=cost(b-u*(b-a))
  else:
   a=p[2];p=q;q=cost(a+u*(b-a))
 return min(best,p,q)
def fit(hidden,scale,values):
 h=[v*scale for v in H]
 z=[(p-q)/2 for p,q in zip(values[::2],values[1::2])]
 E=[(p+q)/2 for p,q in zip(values[::2],values[1::2])]
 K,slope=odd_fit(h,z);geo=geometry(K)
 trials=sorted(search(geo,m,hidden,h,E)for m in range(1,13))
 res,m,t,a,b=trials[0];gap=trials[1][0]-res
 gamma=a+b;lam=b/gamma if gamma else 0
 eta=-slope*4096*m**5/(D*t**4*geo[2])
 accepted=bool(max(map(abs,E))>=1e-12 and res<=1e-11 and gap>1e-12 and .001<=gamma<=.10)
 u,v=exact(K,m,gamma,lam,eta,t,[test*scale])[0]
 return dict(K=K,m=m,t=t,g=gamma,lam=lam,six=eta,loss=res,gap=gap,accepted=accepted,forecast=[v+u,v-u])
if __name__=='__main__':
 records=json.load(open('records.json'));rng=random.Random(990512)
 out=[]
 for i,(hidden,scale,y) in enumerate(records):
  e=[rng.gauss(0,1) for x in y]
  for sd in ([0]if hidden or scale!=1 else [0,1e-14,1e-12,1e-10,1e-8]):
   out.append([i,sd,fit(hidden,scale,[v+sd*z for v,z in zip(y,e)])])
 p=Path('predictions.json')
 p.write_text(json.dumps(out,separators=(',',':')))
 Path('commit.sha256').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  predictions.json\n')
