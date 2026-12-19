# Local two-path calibration. The leading scalar variance factor cancels.
from math import gcd
for m,q,L in [(5,1,5),(5,1,10),(6,2,6),(9,3,9),(10,2,10),(14,2,14)]:
 for alt in (0,1):
  rows=[]
  for a in range(m):
   # Propagate an impulse from the origin along x then y, or along y then x.
   y=[0]*m
   y[(a+q)%m]+=1
   y[a]+=1
   rows.append(y)
  def dist(i,j):return sum((x-y)**2 for x,y in zip(rows[i],rows[j]))
  seen={0};todo=[0]
  while todo:
   i=todo.pop()
   for j in range(m):
    if j not in seen and dist(i,j)==2:
     seen.add(j);todo.append(j)
  assert len(seen)==m//gcd(m,q)
  print(m,q,L,alt,len(seen),next(j for j in range(1,m)if dist(0,j)==2))
