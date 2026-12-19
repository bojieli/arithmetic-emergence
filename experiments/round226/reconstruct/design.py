from exactpath import *
from itertools import combinations
from math import hypot,fsum
def design(q,g,js):
 z=[q[j-1] for j in js]
 a,b,c=[sum(p[k]*p[l] for p in z) for k,l in [(0,0),(0,1),(1,1)]]
 det=a*c-b*b
 if det==0:return None
 assert det>0
 # z=√5 J. Multiply its inverse by √5 to recover the physical response.
 u=[(c*x-b*y)/det for x,y in z]
 v=[(a*y-b*x)/det for x,y in z]
 w=[g[0]*x+g[1]*y for x,y in zip(u,v)]
 sn=5*sum(x*x for x in w)
 if len(js)==2:return sn
 return sn
def metrics(q,g,js):
 z=[q[j-1] for j in js]
 a,b,c=[sum(p[k]*p[l] for p in z) for k,l in [(0,0),(0,1),(1,1)]]
 det=a*c-b*b
 assert det>0
 lmax=(float(a+c)+hypot(float(a-c),2*float(b)))/2
 cond=lmax/sqrt(float(det))
 u=[float((c*x-b*y)/det)*sqrt(5) for x,y in z]
 v=[float((a*y-b*x)/det)*sqrt(5) for x,y in z]
 w=[float(g[0])*x+float(g[1])*y for x,y in zip(u,v)]
 gain=sqrt(8/5*fsum(x*x for x in w))
 return dict(js=list(js),inverse=[u,v],gram_det=float(det)/25,cond=cond,gain=gain,threshold=1.e-6/gain,common=fsum(w))
def run(d):
 raw=[exact(d,j) for j in range(1,21)]
 q=[[x,y/(20*d)] for (x,y),_ in raw]
 g=[raw[-1][1][0],raw[-1][1][1]/(20*d)]
 assert q[9][0]*q[19][1]!=q[9][1]*q[19][0]
 # Select via floating point QR-equivalent pair inverse, then verify winner exactly against all pairs with a numerical tie.
 def score(js):
  (a,b),(c,e)=[list(map(float,q[j-1])) for j in js]
  if not a*e-b*c:return float('inf')
  x,y=map(float,g)
  return hypot(x*e-y*c,y*a-x*b)/abs(a*e-b*c)
 pairs=sorted(combinations(range(1,21),2),key=score)
 best=pairs[0]
 tied=[js for js in pairs if score(js)<=score(best)*1.000001]
 best=min(tied,key=lambda js:design(q,g,js))
 out={k:metrics(q,g,js) for k,js in [('fixed',(10,20)),('best',best),('all',range(1,21))]}
 for k,r in out.items():print(d,k,r['js'] if k!='all' else '',r['cond'],r['threshold'],r['common'])
 return out
if __name__=='__main__':
 Path('designs.json').write_text(json.dumps({d:run(d) for d in (1,2,3)},indent=1))
