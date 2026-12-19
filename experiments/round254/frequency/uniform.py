from config import *
def flat(key,carrier,bias,amplitude):
 n,d=pairs[key]
 k=K0/d**2;H=1+K0-k
 def shape(j):
  x=abs((j+100*d+n//2)%n-n//2)/(15*d)
  return bias+amplitude*cos(3*x*carrier)*exp(-.5*x*x)*(1 if x<=2.5 else .5+.5*cos(2*pi*(x-2.5)) if x<3 else 0)
 u=[shape(i) for i in range(n)]
 v=u[:];read=[]
 def lap(a):
  return [k*(2*z-a[i-1]-a[(i+1)%n])+H*(2*z-a[i-5]-a[(i+5)%n]) for i,z in enumerate(a)]
 for t in range(280*d+1):
  read.append([u[5*d*w] for w in (18,20,22)])
  if t==280*d:break
  l=lap(u)
  S=[x-y/C for x,y in zip(u,l)]
  b=[z/sqrt(1+z*z) for z in S]
  src=[]
  for i,z in enumerate(S):
   f=m=0.
   for j,w in ((i-1,k),((i+1)%n,k),(i-5,H),((i+5)%n,H)):
    h=z-S[j]
    f+=w*(b[i]+b[j])*h
    m+=.5*w*h*h
   src.append(gamma*(f+(1-b[i]**2)**1.5*m)-z**5/d**4)
  g=fp(t)
  u,v=[2*x-y+.04*(g*x-a+r-z/C) for x,y,a,r,z in zip(u,v,l,src,lap(src))],u
 return read
def calculate(key,ic):
 out={}
 for mode in (0,4):
  for s in (1,-1):out[f'{mode}/{s}']=flat(key,.5*ic,.0001 if mode==4 else 0.,.0002*s)
 Path(f'{key}-{ic}-flat.json').write_text(json.dumps(out))
if __name__=='__main__':
 for key in sys.argv[1:] or pairs:
  for ic in (1,2):calculate(key,ic)
