import itertools as it,random,json
from pathlib import Path
def forms(d):
 for r in range(1,d//2+1):
  B=[[0]*d for _ in range(d)]
  for i in range(0,2*r,2):
   B[i][i+1]=1;B[i+1][i]=-1
  yield 'pair'+str(r),B
 if d>=3:
  B=[[0]*d for _ in range(d)]
  for i in range(d):B[i][(i+1)%d]=1;B[(i+1)%d][i]=-1
  yield 'cycle',B
def split(B):
 d=len(B);J=range(d)
 R=[[x%5 for x in row] for row in B]
 alpha=[[]for _ in J];beta=[[]for _ in J]
 piv=[]
 while any(any(row)for row in R):
  i,j=next((i,j)for i in J for j in J if R[i][j]);piv.extend([i,j])
  a=[R[i][t]*pow(R[i][j],-1,5)%5 for t in J]
  b=[R[t][j] for t in J]
  for x in J:alpha[x].append(a[x]);beta[x].append(b[x])
  R=[[(R[x][y]-b[x]*a[y]+b[y]*a[x])%5 for y in J]for x in J]
 f=[j for j in J if j not in piv]
 assert len(set(piv))==len(piv)
 return alpha,beta,f
def H(B,x,y):
 return 3*sum(x[i]*t*y[j]for i,row in enumerate(B)for j,t in enumerate(row)if t)%5
def group(B,g,x):
 v,t=g;u,z=x
 return tuple((a+b)%5 for a,b in zip(v,u)),(t+z+H(B,v,u))%5
def test(B):
 d=len(B);I=range(d);rng=random.Random(148);empty=((0,)*d,0);k=0
 def basis(i,n=1):return tuple(n*(i==j)%5 for j in I),0
 for a,b in it.product(range(5),repeat=2):
  x=(tuple(rng.randrange(5)for i in I),rng.randrange(5))
  y=x
  for r in (basis(0,a),basis(1,b),basis(0,-a),basis(1,-b)):
   y=group(B,y,r)
  assert y==(x[0],(x[1]+a*b)%5)
  for h in I:
   for i in I:
    assert group(B,basis(i,a),group(B,x,basis(h,b)))==group(B,group(B,basis(i,a),x),basis(h,b))
    k+=1
 rad=[a for a in it.product(range(5),repeat=d)if all(sum(x*y for x,y in zip(a,row))%5==0 for row in B)]
 for v in rad:
  for i in I:assert group(B,(v,0),basis(i))==group(B,basis(i),(v,0))
 return len(rad),next((x for x in rad if any(x)),None),k
def symmetry(B):
 d=len(B);I=range(d);s0=s1=0;orbit=set();suborbit=set();n_all=n_fix=fixed=0
 for r in it.permutations(I):
  parity=(-1)**sum(r[i]>r[j] for i in I for j in range(i+1,d))
  for prefix in it.product([1,-1],repeat=d-1):
   sign=prefix+(parity*__import__('math').prod(prefix),)
   axial=r[-1]==d-1 and sign[-1]==1
   n_all+=1;n_fix+=axial
   val=B[r[0]][r[1]]*sign[0]*sign[1]
   if val and all(B[r[i]][r[j]]*sign[i]*sign[j]==val*B[i][j] for i in I for j in range(i+1,d)):
    orbit.add(r[0]);s0+=1;fixed+=axial
    if val==1:suborbit.add(r[0]);s1+=1
 return n_all,s0,s1,len(orbit),len(suborbit),fixed,n_fix
if __name__=='__main__':
 with open('algebra.txt','w')as out:
  print('d type rank nullity zero_axes central_n direction opchecks SO lifted fixed_counter orbit_lift orbit_fixed axial_lift axial_all',file=out)
  for d in range(2,7):
   for name,B in forms(d):
    _,_,free=split(B);n,dir,j=test(B)
    assert n==5**len(free)
    print(d,name,d-len(free),len(free),sum(not any(row) for row in B),n,''.join(map(str,dir))if dir else '-',j,*symmetry(B),file=out,flush=True)
