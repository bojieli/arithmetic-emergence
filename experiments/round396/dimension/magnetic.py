from fractions import Fraction as F
from math import comb
T=[[1],[0,1]]
for j in range(2,31):
 t=[0]+[2*a for a in T[-1]]
 for i,a in enumerate(T[-2]):t[i]-=a
 T.append(t)
def multiply(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
    for j,v in enumerate(b):out[i+j]+=u*v
 return out
def add(a,b,c=1):
 y=a+[0]*max(0,len(b)-len(a))
 for i,v in enumerate(b):y[i]+=c*v
 return y
v=add([2],T[5],-2)
G=add([F(i,25) for i in v],multiply(v,v),F(1,300))
p=[9*t for t in multiply(G,G)]
steps=list(zip([1,-4,6,-9,11,-14,16,0],[73920,13860,-9240,-2464,2016,264,-231,-78125]))
for i,u in steps:
 for j,w in steps:p=add(p,T[abs(i-j)],-F(u*w,78125**2))
for _ in range(2):
 assert sum(p)==0
 p=[sum(p[:i+1]) for i in range(len(p)-1)]
n=len(p)-1
exec(open('positive.py').read().split('n=len(p)-1')[1].split("print('Bernstein")[0])
lo,hi,num=bound(F(809,1000),F(1))
print('lower and upper bounds for (9G²−|D−1|²)/(1−cos k)²',float(lo),float(hi),'intervals',num)
assert lo>0
