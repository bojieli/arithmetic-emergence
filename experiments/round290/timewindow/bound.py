from fractions import Fraction as F
def logpart(y):
 z=(y-1)/(y+1);n=32
 low=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
 high=low+2*z**(2*n+1)/((2*n+1)*(1-z*z))
 return low,high
def gain(x,p):
 a=logpart(F(2));b=logpart(F(x)/2**p)
 return [F('.968')+F('.008')*(p*r+s) for r,s in zip(a,b)]
u,U=gain('84.79318771573914',6)
v,V=gain('35.209983648649875',5)
print('upper product minus one',float(U*V-1))
assert U*V<1
# Include exact reciprocal and conservatively bound both models.
v=min(v,1/U);V=max(V,1/u)
assert u>1 and V<1
k=F('.20890894205034952')
L=12*(1+k)
A=1+u-F('.04')*L;B=1+v-F('.04')*L
assert A*B-2>U-v
print('min AB-2 bound',float(A*B-2),'max |A-B|',float(U-v))
delta=F(1,25**2+36**2+16**2)
alpha=F('.16')*k
T=510000000
assert T>=1280 and 1920/(alpha*T)<=delta/4
print('lower sigma',float(delta/6),'for windows >=',T,'d²')
