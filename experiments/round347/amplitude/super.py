import math
from collections import Counter
alpha=1.0000092692679048;K0=.20890894205034952
mu=alpha*K0;c=math.sqrt(alpha*(1+K0))
def moments(tag):
 s=Counter({(0,0,0):1});out=[]
 for m in range(8):
  p=[s[0,0,i] for i in range(5)]
  assert p[1]==p[4] and p[2]==p[3]
  out.append((2*p[0]-p[1]-p[2],p[1]-p[2]))
  v=Counter()
  for (x,y,l),w in s.items():
   v[x,y,l]+=4*w
   for h in (-1,1):
    v[(x+h)%5,y,l]-=w
    v[x,(y+h)%5,(l+h*int(tag[x]))%5]-=w
  s=v
 return out
x=moments('01234');y=moments('01214')
assert x[:7]==y[:7] and x[7]!=y[7]
print('moments',x,y)
T=32;omega=100;rho=40
a=c*omega
M=math.exp(T*rho/(a+math.sqrt(a*a-rho)))
r=8*mu/rho
error=2*M*r**7/(1-r)
print('high frequency M',M,'maximum discrepancy',error)
n=12500
# At the allowed k sample nodes, the function interpolated is the entire
# detector waveform, with the cosine(8k) factor included when needed.
L=44;assert c*T+8<=L
loge=(math.log(1+4*mu*T*T)+(n+1)*math.log(L*omega)-math.lgamma(n+2))/math.log(10)
# Lobatto nodes on [0,2]. Sum of absolute Lagrange weights at 100 is T_n(99).
u=n*math.acosh(omega-1)
logtv=(u-math.log(2)+math.log1p(math.exp(-2*u)))/math.log(10)
print('log10 per channel remainder',loge,'log10 variation',logtv,'log10 lower on global peak',logtv-.5*math.log10(2*(n+1)))
assert loge<=-20 and error<2e-6
