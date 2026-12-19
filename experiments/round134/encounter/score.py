from run import *
from collections import defaultdict
def group(data,n,kind):
 groups=defaultdict(list)
 for job,rr in data:
  d,q,a,b,s,law,g,L,p,A,r=job
  _,peak,x,y,z,w,m,pos=rr[n]
  Z=complex(x,y)
  C=complex(z,w)*(20/m if kind and m>=1e-6 else 0 if kind else 1)
  active=g and min(a,b)>=0
  ans=(q*a*b+r)%5 if active else None
  tag=(d,q,s,L,A,r,'off' if not g else 'missing' if not active else 'absent' if not p else 'on')
  groups[tag].append((read(Z)==ans,read(C)==(ans if p else None),abs(Z),abs(C),peak,m,pos,read(C)!=None,read(Z)!=None))
 return groups
def report(groups):
 for k,rows in groups.items():
  a,b,z,c,p,m,x,y,u=zip(*rows)
  print(k,len(rows),sum(a),sum(b),'Z %.3g..%.3g C %.3g..%.3g peak %.3g mass %.3g pos %.3g triggers %d %d'%(min(z),max(z),min(c),max(c),max(p),min(m),min(x),sum(u),sum(y)))
data=[[j+[.25,0],[[r['t'],r['peak'],*r['Z'],*r['C'],r['mass'],r['pos']]for r in rr]]for j,rr in json.load(open('results.json'))]
strong=json.load(open('contrast.json'))['cases']
for ds,k in [(data,0),(data,1),(strong,1)]:
 report(group(ds,3,k))
 for n in [0,1,2,4]:
  print('sample',n)
  report({t:v for t,v in group(ds,n,k).items()if len(v)==25 and t[-1]=='on' and t[4]>0})
for n in range(10):
 g=group(json.load(open('precision.json')),n,1)
 print('bits',16+n*4,[(k[4],k[-1],len(r),sum(v[0]for v in r),sum(v[1]for v in r))for k,r in g.items()])
