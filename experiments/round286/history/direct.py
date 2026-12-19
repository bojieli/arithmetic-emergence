from exact import geometry,step,D
from math import *
import random
K=.20890894205034952;C=12*(1+K);g=.032
def check(seed,mag,t):
 rng=random.Random(seed)
 L=40;N=5*L
 state=[[rng.uniform(-.08,.08) for i in range(N)] for j in range(4)]
 dec=[list(map(D,row)) for row in state]
 exact=step(dec,geometry(1,mag),t)[0]
 phi=[sin(2*pi*z/5) for z in range(5)]
 def combine(a,b):return [[float(x)+float(y)*q for q in phi] for x,y in zip(a,b)]
 q=combine(state[0],state[2]);prev=combine(state[1],state[3])
 expected=combine(exact[0],exact[2])
 n=[sum(row)/5 for row in q]
 def links(i):
  w,x=divmod(i,5)
  for j in (-5,-4,-1,1,4,5):
   f={5:1.,4:0.,1:K}[abs(j)]
   s={5:0.,4:.2*K,1:.8*K}[abs(j)]
   yield 5*w+(x+j)%5,0,f,s
   yield i,mag*x*j,f,s
   yield 5*((w+j)%L)+x,0,f,s
 def filt(a):
  return [x-sum(f*(x-a[j]) for j,_,f,_ in links(i))/C for i,x in enumerate(a)]
 S=filt(n);B=[x/sqrt(1+x*x) for x in S]
 Y=[0.]*N
 out=[row[:] for row in q]
 fp=-.8+.2*log(35.209983648649875 if t%4 in (1,2) else 84.79318771573914)
 for i in range(N):
  Y[i]=-S[i]**5
  for z in range(5):out[i][z]=(2+.04*fp)*q[i][z]-prev[i][z]
  for j,d,f,s in links(i):
   dr=S[i]-S[j]
   Y[i]+=g*f*((B[i]+B[j])*dr+.5*dr*dr*(1-B[i]**2)**1.5)
   for z in range(5):
    u=q[i][z]-q[j][(z+d)%5]
    c=u-n[i]+n[j]
    out[i][z]+=.04*(-f*u+g*s*(B[i]+B[j])*c)
    Y[i]+=.1*g*s*c*c*(1-B[i]**2)**1.5
 err=max(abs(out[i][z]+.04*y-expected[i][z]) for i,y in enumerate(filt(Y)) for z in range(5))
 print(seed,mag,t,err)
 assert err<1.e-14
for mag in [0,1]:
 for t in range(4):check(2860+t,mag,t)
