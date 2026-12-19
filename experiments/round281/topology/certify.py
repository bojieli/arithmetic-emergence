"""Fixed-point integer interval arithmetic, independent of numerical roots except candidate brackets."""
from math import gcd,pi,cos,sin,atan2
S=10**96
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):
 a=x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]
 return min(a)//S,-(-max(a)//S)
def div(x,b):return x[0]//b,-(-x[1]//b)
def I(n):return n*S,n*S
def atan_inv(n):
 t=I(0)
 for j in range(110):t=add(t,div(I((-1)**j),n**(2*j+1)*(2*j+1)))
 return add(t,(-1,1))
PI=add(mul(I(16),atan_inv(5)),mul(I(-4),atan_inv(239)))
def trig(t,sign=-1):
 # |t|<=4. Truncated cos/cosh with absolute remainder < exp(4)*4^182/182! < 10^-96.
 assert max(map(abs,t))<=4*S
 z=mul(I(sign),mul(t,t));a=b=I(1)
 for n in range(1,91):
  a=div(mul(a,z),2*n*(2*n-1));b=add(b,a)
 return add(b,(-1,1))
def Pmake(q,r):
 D=[mul(I(2),trig(div(mul(I(2*min(j*r%q,q-j*r%q)),PI),q))) for j in range(q)]
 def P(t):
  def det(diag):
   prev,x=I(0),I(1)
   for d in diag:
    prev,x=x,add(mul(add(t,neg(d)),x),neg(prev))
   return x
  # cycle determinant with x=0,y=0 plus 4
  return add(add(det(D),neg(det(D[1:-1]))),I(2))
 return P
def bracket(P,t,target,rad):
 x=round(t*10**15)*(S//10**15)
 a,b=x-rad,x+rad
 f,g=P((a,a)),P((b,b))
 assert f[1]<target<g[0] or g[1]<target<f[0],(t,target,f,g)
 return a,b
def lower(x):return min(abs(x[0]),abs(x[1])) if x[0]*x[1]>0 else 0
def bound(A,B):
 # All q disjoint connected inverse intervals |P|<=R by two sign-bracketed roots per level
 bands=[(min(x[0],y[0]),max(x[1],y[1]))for x,y in zip(A,B)]
 assert all(max(x[0],y[0])>min(x[1],y[1])for x,y in zip(A,B))
 gaps=[y[0]-x[1]for x,y in zip(bands,bands[1:])]
 assert min(gaps)>0
 prod=[]
 for i,(a,b) in enumerate(bands):
  z=S
  for j,(c,d) in enumerate(bands):
   if i!=j:z=(z*max(c-b,a-d))//S
  prod.append(z)
 return bands,min(gaps),min(prod)
edges={}
for row in open('edges.txt'):
 fields=row.split()
 q,r,j=map(int,fields[:3])
 edges[q,r,j]=[float(x)for x in fields[3:]]
rows=[line.split() for line in open('meshes.txt').read().splitlines()[1:]]
fold=[line.split() for line in open('folded.txt').read().splitlines()[1:] if not line.startswith('nonprimitive')]
assert len(rows)==224 and len(fold)==28
print('m r lower_gap_min_band nearest_signed_C observed_plus observed_minus')
for q in [3,5,7,9,11]:
 for r in range(1,q//2+1):
  if gcd(q,r)!=1:continue
  P=Pmake(q,r)
  plus,minus=[[bracket(P,t,j*S,S//10**11)for t in edges[q,r,j]]for j in [4,-4]]
  B,g,_=bound(plus,minus)
  lowergap=B[-1][0]-B[-2][1]
  assert lowergap>0
  C=(-pow(r,-1,q)+q//2)%q-q//2
  def audit(k):
   vals=[]
   target=C if k==r else -C
   for row in rows:
    if int(row[0])!=q or int(row[1])!=k:continue
    n=int(row[2]);u,v,w,ctrl,theta,phi,raw,cc=map(float,row[4:12])
    assert max(abs(u-target),abs(v-target),abs(ctrl),abs(cc))<1e-8
    assert max(abs(z-2*pi*target/q) for z in [theta,phi])<1e-8
    if n==1:assert max(abs(raw),abs(w))<1e-8
    if n>=8:
     assert abs(w-target)<1e-8
     vals.append(round(w))
   assert len(vals)==4
   return vals[0]
  print(q,r,'%0.10f'%((lowergap*10**10//S)/1e10),C,audit(r),audit(-r))
print('max_folded_residual_unitarity_loop_det_reverse',*[format(max(float(t[j])for t in fold),'.3g')for j in range(2,7)])
print('min_overlap_embedded',min(float(row[12])for row in rows))
print('N4_bare_mismatch',sum(abs(float(w[4])-float(w[6]))>.5 for w in rows if int(w[2])==4))
