import math as f
m=.4156269378
R=24;c=f.sqrt(.95);L=2*R/c
def b(t,v):
 if t<=v*t+L:return 1
 j=f.sqrt(t*t-(v*t+L)**2)
 z=m*j
 amp=f.sqrt(2/(f.pi*z*(1-3/(4*z*z))))*(1+3/(2*z))
 return min(1,m*m*R**3*amp*(t+f.sqrt((v*t+L/2)**2+.6*(L/2)**2))/(3*c**3*j*j))
for v in [0,.22,.25,.3,.4,.5,.6,.75,.9]:
 for T in [256,512,600,640,720,768,900]:
  q=b(T,v);p=b(T/2,v)
  z=(1+q/2+f.sqrt(q*q/4+2*p*p))/3
  print(v,T,round((1+q)/2,4),round(z,4))
