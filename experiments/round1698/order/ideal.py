import math
def phase(beta,k,d):
 z=-.30
 x=math.sqrt(1-z*z)
 y=z*math.sin(math.radians(2*beta))
 w=z*math.cos(math.radians(2*beta))
 H=w+k*x*x
 if H<-1:return H,None
 def rhs(x,y,w):return (-d*y,d*x*(1-2*k*w),2*d*k*x*y)
 for j in range(19172):
  u=rhs(x,y,w)
  a,b,c=rhs(x+u[0]/2,y+u[1]/2,w+u[2]/2)
  x,y,w=x+a,y+b,w+c
  assert abs(w+k*x*x-H)<1e-6
  if x<=0:return H,j+1+24
 return H,None
for site,k,d in [('core',-.99,.0003112),('sensor',-.96,.0003193)]:
 for beta in [0,22.5,45,67.5,90]:
  h,t=phase(beta,k,d);g,s=phase(-beta,k,d)
  assert abs(h-g)<1e-10
  print(site,beta,h,t,s)
