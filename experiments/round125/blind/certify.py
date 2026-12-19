"""Fixed-time precision from exact return polynomials and a tail inequality."""
from fractions import Fraction as F
from math import comb,floor,log2
from limit import K,eta,M
from returns import measured
from pathlib import Path
import json
D=60
def mul(a,b):
 out=[0]*min(len(a)+len(b)-1,D+1)
 for i,x in enumerate(a):
  if x:
   for j in range(min(len(b),D+1-i)):
    if b[j]:out[i+j]+=x*b[j]
 return out
def add(a,b):
 return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def minus(a):return [-z for z in a]
def scale(c,a):return [c*x for x in a]
X=[1+eta,-1]
Y=[1+1/eta,-1]
Z=mul(X,Y)
# four-tick displacement entry and trace decrement, in t=.04 K epsilon² L
A=add(add(mul(Z,Z),scale(-2,Z)),add([1],minus(mul(X,X))))
V=mul([0,-1],mul([M-2,-1],[2*M,-M-2,1])) # −2u
powers=[[1]]
for _ in range(D):powers.append(mul(powers[-1],V))
def cert():
 # Bound the uncomputed tail by positive coefficient majorants at |L|=100.
 t=4*K
 assert max(1+eta+t,1+1/eta+t)<3
 assert 100*t*(M-2+t)*(2*M+(M+2)*t+t*t)<60**2
 return 10*110*3**60*F(12,100)**61
def evaluate(mom,e):
 n=int(10/e)
 def cheb(k):
  result=[0]
  for j in range(min(k,D)+1):
   result=add(result,scale(comb(k+1+j,2*j+1),powers[j]))
  return result
 co=add(mul(A,cheb(n-1)),minus(cheb(n-2)))
 return e*sum(m*z*(K*e**2/25)**i for i,(m,z) in enumerate(zip(mom,co)))
def short(delta,e):
 old=[]
 row=[1]
 observed=[]
 step=K*e*e/25
 for i in range(41):
  observed.append(e*sum(x*y for x,y in zip(row,delta)))
  a=(X[0] if i%4 in (0,3) else Y[0])-6*step
  old,row=row,add(mul([a,step],row),minus(old))
 return max(map(abs,observed))
def bits(separation,uncertainty=0):
 p=1+floor(-log2(float(separation/2)))
 assert 2*F(1,2**p)<separation-uncertainty<4*F(1,2**p)
 assert separation+uncertainty<4*F(1,2**p)
 return p
def main():
 tail=cert()
 delta=[a-b for a,b in zip(measured(5,35,1,D),measured(7,35,1,D))]
 L=[sum(comb(i,j)*6**(i-j)*(-1)**j*delta[j] for j in range(i+1)) for i in range(D+1)]
 short_gap=short(delta,F(1,128))
 print('short',float(short_gap),bits(short_gap),'tail per record',float(tail))
 out=[]
 for j in range(13):
  e=F(1,2**j)
  gap=abs(evaluate(L,e))
  out.append(dict(j=j,gap=float(gap),bits=bits(gap,2*tail)))
 print(out)
 Path('certify.json').write_text(json.dumps(dict(tail=float(tail),short_gap=float(short_gap),
      short_bits=bits(short_gap),long=out),indent=1)+'\n')
if __name__=='__main__':main()
