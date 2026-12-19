from fractions import Fraction as Q
import json
# Upper bounds rounded up, multiples of 10^-9.
def ceildiv(a,b):return (a+b-1)//b
def bound(L):
 def radius(k):
  b=Q(3,1000)
  for m in [4,34,-26]:
   for sign in [-1,1]:
    if (m-sign*k)%L==0:
     assert (m==k and sign==1) or (L==60 and sign==1 and m*k==-884)
   for j in range(3,1001,2):
    if (m*j-k)%L==0 or (m*j+k)%L==0:b+=Q(24,25*j*j-1)
  return ceildiv(b.numerator*10**9,b.denominator)
 return [radius(k) for k in (4,34,-26)]
B={n:bound(n) for n in range(36,1395,12)}
B[1396]=[75000000]*3
for n,r in B.items():
 assert max(r)<=102000000
 assert (2*r[0]+sum(r[1:]))*101<=31*10**9
print(len(B)-1,max((max(r),n) for n,r in B.items() if n<1396))
print(max((2*r[0]+sum(r[1:]),n) for n,r in B.items() if n<1396))
json.dump(B,open('bounds.json','w'),indent=1)
