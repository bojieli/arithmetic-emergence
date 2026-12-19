"""Fixed-point numerical part. See bound.md for coverage and rounding."""
from decimal import Decimal as D,getcontext
from math import isqrt
import json
getcontext().prec=170
B=10**125
L=int(D('1.20890894205034952')*12*B)
R=int(B*(1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))))
A=[int(x*B)for x in json.load(open('robust.json'),parse_float=D)]
assert sum(map(abs,A))<3131*B and len(A)==121
def error(l):
 v=B+R-l//25;w=B+B*B//R-l//25
 coef=(v,w,w,v);gs=(B,R,R,B)
 p=B-l//50
 a,b,c,d=B,0,0,B
 for t in coef:a,b,c,d=t*a//B-c,t*b//B-d,a,b
 z=(a+d)//2;assert -B+8*B//100000<z<=B+100
 Q=c+(d-a)*p//B-b*p*p//(B*B)
 f=B
 for _ in range(3):
  z=isqrt((B+z)*B//2);f=f*B//z
 s=(B-z)//2
 assert abs(s)<B//25
 u=B
 for j in range(32,0,-1):u=B+u*s*2*j//((2*j+1)*B)
 E=200*Q*u*f//(B*B)
 y,x=p,B;acc=0
 for j,a in enumerate(A):
  acc+=a*x//gs[j%4]
  y,x=x,coef[j%4]*x//B-y
 return acc-E
M=12500
worst=0
for i in range(M+1):
 l=L*i*i//(M*M+i*i)
 worst=max(worst,abs(error(l)+error(L-l)))
print('maximum paired grid error',D(worst)/(2*B))
assert worst<82*B//1000
assert D(2)*D('1e11')/(D('1.01')**5000*D('.01'))<D('1e-8')
print('analytic tail < 1e-8, grid allowance .041, relative interpolation factor .08')
print('upper bound',(D('.041')+D('1e-8'))/D('.92')+D('1e-8'))
