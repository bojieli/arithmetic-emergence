import math
from collections import defaultdict
D=defaultdict(dict)
for line in open('raw.txt'):
 m,q,L,alt,d,j,A,g,t,h,y,z,p=map(float,line.split())
 assert p<.3 and d==m//math.gcd(int(m),int(q)) and j in (q,m-q)
 D[int(m),int(L),int(d),int(alt)][A,g,t,h]=y,z
assert len(D)==12
for (m,L,d,alt),u in D.items():
 t=3 if L==d else d
 def v(A,g):return u[A,g,t,d-1][1]
 if not alt and L!=d:
  assert all(abs(u[A,0,d-1,d-2][1]-1)<1e-12 for A in [.05,.1])
  assert max(v(.1,0),v(.05,0))<1e-13
  assert abs(v(.1,.032)/v(.05,.032)-4)<.001
 if alt and L!=d: assert abs(v(.1,0)**2-((d*d+3)/4))<1e-12
 if L==d and not alt:assert abs(v(.1,0)-3)<1e-12
 print(m,L,d,alt,'free',v(.1,0),'coupled',v(.1,.032),'ratio',v(.1,.032)/v(.05,.032),'absolute',u[.1,.032,t,d-1][0])
