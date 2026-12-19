from spectra import *
import math
from packets import packets
B=[[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]]
J=range(4)
assert all(sum(B[i][k]*B[k][j]for k in J)==-3*(i==j)for i in J for j in J)
B=[row+[0]for row in B]+[[0]*5]
with open('dense.txt','w')as out:
 print('radical and operator checks',test(B),file=out)
 for allowed in [(1,),(1,-1)]:
  groupcount=0;axes=set();pairs=set();ordered=set()
  for r in it.permutations(J):
   parity=(-1)**sum(r[i]>r[j]for i in J for j in range(i+1,4))
   for s in it.product([1,-1],repeat=4):
    if parity*math.prod(s)<0:continue
    if any(all(s[i]*s[j]*B[r[i]][r[j]]==t*B[i][j] for i in J for j in J) for t in allowed):
     groupcount+=1;axes.add((r[0],s[0]));ordered.add((r[0],r[1]));pairs.add((r[0],s[0],r[1],s[1]))
  print('counter factors, group order, signed axes, ordered lines, signed pairs',allowed,groupcount,len(axes),len(ordered),len(pairs),file=out)
 for chi in [1,2]:
  energy,free,n=weyl(B,chi);assert free==[4] and n==25
  full=[y for j in range(5)for y in energy([0]*4+[tau*j/5])]
  err=max(abs(sum((10-t)**(i+1)for t in full)/len(full)-ref)for i,ref in enumerate(direct(B,chi)))
  print('chi, gap, split, moment error',chi,min(full),full[1]-full[0],err,file=out)
  print('block spectrum',*full[:25],file=out)
  for h in [.05,.01,.002]:
   cd=lambda p:(energy([t*h for t in p]+[0])[0]-2*full[0]+energy([-t*h for t in p]+[0])[0])/h**2
   vectors=[[int(j==i)for j in J]for i in J]+[[((j==i)+s*(k==i))/sqrt(2)for i in J]for j,k in it.combinations(J,2)for s in [1,-1]]
   c=[cd(v)for v in vectors]
   print('step min_curvature max_curvature',h,min(c),max(c),file=out)
  for sigma in (.18,.045):
   print('packet',*packets(5,'dense',B,chi,64,sigma),file=out)
