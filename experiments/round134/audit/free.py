from decimal import Decimal as D,getcontext
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
tau=D('6.283185307179586476925286766559005768394338798750211641949889184615632812572417997256069650684234135964')
def cosine(t):
 t=t%tau
 if t>tau/2:t-=tau
 if t< -tau/2:t+=tau
 s=v=D(1)
 for i in range(2,140,2):
  v*=-t*t/(i*(i-1))
  old=s;s+=v
  if s==old:break
 return s
def calc(job):
 d,spin,L,prec=job
 getcontext().prec=prec
 ep=1/D(d);dt=ep/5;K=D('.20890894205034952');k=K*ep*ep;J=1+K-k
 eta=1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))
 H=((1+1/eta)/2)**2
 omega2=(1+eta**2)*H*K*(5-D(5).sqrt())/4;c2=(1+eta**2)*H*(1+K)/2
 wave=D('.22')*spin
 v0=(omega2+c2*wave**2).sqrt()/H
 N=L*d*5
 f=[D('.15')*cosine(tau*j/(40*d))**16 for j in range(10*d)]
 rings=[cosine(tau*j/N)for j in range(N)]
 steps=[0,12*d,24*d,32*d,40*d]
 F=[[]for s in steps]
 def mul(x,y):
  a,b,c,d=x;e,f,g,h=y
  return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
 for l in range(N):
  # symmetric compact envelope, discrete transform, centered axial origin
  a=2*cosine(tau*l/N-wave*dt);u=D(1);v=a/2;z=f[0]
  for j in range(1,len(f)):
   z+=2*f[j]*v;u,v=v,a*v-u
  lam=k*((5-D(5).sqrt())/2+2-2*rings[l])+2*J*(1-rings[5*l%N])
  x=1+eta-D('.04')*lam;y=1+1/eta-D('.04')*lam
  X=(x,-1,1,0);Y=(y,-1,1,0)
  Q=mul(mul(X,X),mul(Y,Y))
  M=(D(1),D(0),D(0),D(1));n=0
  for i,s in enumerate(steps):
   nt=s//4
   if nt>n:
    k0=nt-n;A=Q
    while k0:
     if k0%2:M=mul(A,M)
     A=mul(A,A);k0//=2
    n=nt
   _,_,c,t=M
   F[i].append((z*(c*(eta-D('.02')*lam)+t),-z*c*dt*v0))
 rows=[]
 for arr in F:
  re=im=mass=D(0)
  for j,(a,b) in enumerate(arr):
   c,t=arr[j-N//5]
   re+=a*c+b*t;im+=b*c-a*t;mass+=a*a+b*b
  rows.append([str(re*dt/(20*N)),str(im*dt/(20*N)),str(mass*dt/N)])
 print(job,rows[3][0][:32],float(rows[3][0]),float(rows[3][1]),float(rows[3][2]),flush=True)
 return job,rows
if __name__=='__main__':
 jobs=[(d,1,40,55)for d in [4,5,6,7,8,10,12,16,24]]+[(8,j,40,55)for j in [0,-1]]+[(8,1,80,55),(4,1,40,80),(8,1,40,80),(16,1,40,80)]
 with ProcessPoolExecutor(3)as pool:out=list(pool.map(calc,jobs))
 Path('free.json').write_text(json.dumps(out,indent=1))
