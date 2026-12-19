from decimal import Decimal as D,getcontext
import math
getcontext().prec=55
A=D('84.79318771573914')
K=D('.20890894205034952')
C=12*(1+K)
t=D('.04')
def fp(A):return A.ln()/5-D('.8')
B=A+t*A*(fp(A)-D('.2')-C)
X=float(A);Y=X+.04*(X*(.1*math.log(X*X)-1)-12*(1+float(K))*X)
for name,m,n in [('decimal regenerated',fp(A),fp(B)),('decimal fixed',fp(A),fp(D('35.209983648649875'))),('floating slopes ideal dt',D(.2*math.log(X)-.8),D(.2*math.log(Y)-.8))]:
 x,y=1+t*m,1+t*n
 p=((x+y)/2-(((x-y)/2)**2+1).sqrt())/t
 eta=x-p*t
 gmin=2/(1+eta)
 assert p<0
 print(name,'p',float(p),'homogeneous phase per tick',math.asin(math.sqrt(float(((2+x+y)**2-((1+x)*(1+y))**2)/4)))/2)
 for eps in map(D,['1','.125','.015625']):
  d=eps**2/(1+eps**2)**D('1.5')
  energy=-p/(d*gmin*D('.001'))
  gap=D('.215918257142067')*eps**2
  print(eps,float(energy),float((energy/gap).sqrt()))
