from fractions import Fraction as F
from math import comb
def add(*p):
 r=[sum(row[i] for row in p if i<len(row)) for i in range(max(map(len,p)))]
 while len(r)>1 and not r[-1]:r.pop()
 return r
def mul(a,b):
 r=[0]*(len(a)+len(b)-1)
 for i,z in enumerate(a):
    for j,w in enumerate(b):r[i+j]+=z*w
 return r
def times(c,a):return [c*z for z in a]
T=[[1],[0,1]]
for i in range(2,31):T.append(add(mul([0,2],T[-1]),times(-1,T[-2])))
v=add([2],times(-2,T[5]))
G=add(times(F(1,25),v),times(F(1,300),mul(v,v)))
a=[73920,13860,-9240,-2464,2016,264,-231,-78125]
d=[1,-4,6,-9,11,-14,16,0]
assert all((j-1)%5==0 for j in d[:-1])
A2=add(*[times(F(b*c,78125**2),T[abs(j-k)]) for b,j in zip(a,d) for c,k in zip(a,d)])
R=add(times(9,mul(G,G)),times(-1,A2))
for _ in range(2):
 assert sum(R)==0
 R=[sum(R[:i+1]) for i in range(len(R)-1)]
def certify(lo,hi):
 n=len(R)-1
 # x=(lo + hi*z)/(1+z)
 b=[sum(a*comb(n-i,k-j)*comb(i,j)*lo**(i-j)*hi**j for i,a in enumerate(R) for j in range(i+1) if 0<=k-j<=n-i)/comb(n,k) for k in range(n+1)]
 if min(b)>0:return min(b),max(b),1
 assert hi-lo>F(1,2**15)
 x,y=certify(lo,(lo+hi)/2),certify((lo+hi)/2,hi)
 return min(x[0],y[0]),max(x[1],y[1]),x[2]+y[2]
lo=F(809,1000)
assert (4*lo-1)**2<5
print('degree',len(R)-1,'bounds and subinterval count',certify(lo,F(1)))
