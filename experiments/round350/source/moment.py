from score import *
from fractions import Fraction as F
def deriv(j,n):
 # coefficient of x^n in the cardinal interpolation basis
 b=[]
 for a in j:
  z=[F(1)]
  for h in j:
   if h==a:continue
   z=[(y-h*x)/(a-h)for x,y in zip(z+[0],[0]+z)]
  b.append(float(z[n]))
 return b
def extract(key,width,k):
 _,S,A=load(key);t,q,f,v,d,b,M=A
 ids=[0,k,k+1,k+2]
 ks=[0]+[1e-6*2**i for i in range(18)]
 w=deriv([F(ks[i])**2 for i in ids],1)
 I=[-6*fsum(a*(x[2*i+1]-x[1]) for i,a in zip(ids,w))for x in zip(*S)]
 w=deriv(range(-width,width+1),3)
 U=[];V=[]
 for i in range(6,len(I)-6):
  U.append(fsum(a*(x-I[i])for a,x in zip(w,I[i-width:i+width+1]))/8**3)
  V.append(q[round((S[0][i]-t[0])/(t[1]-t[0]))])
 print(key,width,ks[k],*['%.6g'%x for x in (rms(U),rms(V),err(U,V)/rms(V),rms(U)/rms(V))])
for key in ['sync','still','lag','rev','fine','box','n0','near','breathe0.125']:
 if Path(key+'.gz').exists():
  for w,k in [(3,6),(4,6),(5,6),(5,7),(5,8)]:extract(key,w,k)
