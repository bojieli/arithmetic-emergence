# At fixed s compare the complete reduced first-contact profiles, without decoding.
from math import cos,log,tau
D=tau/5
def sample(w,x,s,k):
 def f(y):return y*log(abs(y)) if y else 0
 t=w*D/84
 return sum(f(cos(4*t+D*(z-x*s+k*x)+.342)+cos(3*t+2*D*(z+x*s)+.731)) for z in range(5))/5
err=0; cases=0
for s in range(1,5):
 for a in range(5):
  for k in range(5):
   other=(a*(2*s-k)*pow(2*s,-1,5))%5
   err=max(err,max(abs(sample(w,a,s,k)-sample(w,other,s,0)) for w in range(420)))
   cases+=1
print(cases,err)
