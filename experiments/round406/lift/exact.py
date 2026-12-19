# coefficients (p,q) represent p+q*sqrt(5); determinants use only integers
import itertools
def mul(a,b):return (a[0]*b[0]+5*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def sign(a):
 p,q=a
 if p<0:return -sign((-p,-q))
 if q>=0:return int(bool(p+q))
 return 1 if p*p>5*q*q else -1
def check(f,k,j):
 # multiply the shifted matrix M−(3/20)(k/2)^2 I by 80
 ds=[(40-3*k*k-a,-b) for x in f for a,b in [[(20,0),(-5,5),(-5,-5),(-5,-5),(-5,5)][(j+k*x)%5]]]
 def path(l):
  p,q=(0,0),(1,0)
  for d in l:p,q=q,sub(mul(d,q),mul((100,0),p))
  return q
 for n in range(1,5):
  if sign(path(ds[:n]))<0:return False
  assert sign(path(ds[:n]))>0
 det=sub(sub(path(ds),mul((100,0),path(ds[1:4]))),(200000,0))
 assert sign(det)!=0
 return sign(det)>0
winners=[];fails={}
for t in itertools.product(range(5),repeat=4):
 f=(0,)+t
 v=[check(f,2,j) for j in range(5)]
 if all(v):
  assert all(check(f,1,j) for j in range(5))
  winners.append(f)
 else:fails[f]=v.index(False)
print(len(fails),winners)
assert winners==[(0,1,2,3,4),(0,4,3,2,1)]
