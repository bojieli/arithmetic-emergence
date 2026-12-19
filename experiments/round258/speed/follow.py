from sample import *
def charged(r):
 gap=4-XY(r,0,0)[-1]
 target=sqrt(beta*K*gap)
 print('harmonic',r,'gap %.12g target %.12g finite_squared_deficit %.12g'%(gap,target,2*sqrt(beta*K*gap*(1-gap/4))))
 print('epsilon diagonal_angle speed_over_c deficit_over_e')
 for j in (0,1,3,5,7,9,11,14,18):
  e=2**(-j)
  t=sqrt(e*sqrt(K*gap/beta)/(75*(1+K)))
  l,g=bands(r,e,[t]*3)[-1]
  ratio=hypot(*g)*scaled_der(l)/(4*sqrt(l)*smooth(e))
  print(' '.join('%.12g'%v for v in [e,t,ratio,(1-ratio)/e]))
  assert ratio**2<=1-2*sqrt(beta*K*gap*(1-gap/4))*e
 assert abs((1-ratio)/e-target)<1.e-6
def flow(L,e):
 k,h=weights(e)
 p=[tau*j/L for j in (2,5,9,4)]
 l=[4*k*sin(t/2)**2+4*h*sin(2.5*t)**2 for t in p]
 a=[phase(t)for t in l];b=[sin(v)/sqrt(t)for v,t in zip(a,l)]
 A=[b[i]*(cos(p[i])-1)for i in range(3)]
 B=[b[i]*(cos(5*p[i])-1)for i in range(3)]
 w=[A[i-2]*B[i-1]-A[i-1]*B[i-2]for i in range(3)]
 w=[x/hypot(*w)for x in w]+[1.]
 # Even three modes and a fourth standing wave odd in space and time.
 def time(x,n):
  return -sum(w[i]*cos(p[i]*x)*sin(a[i]*n)*sin(a[i]) for i in range(3))+sin(p[3]*x)*cos(a[3]*n)*sin(a[3])
 def filtered(x,n):
  return sum(w[i]*cos(p[i]*x)*cos(a[i]*n)*b[i]for i in range(3))+sin(p[3]*x)*sin(a[3]*n)*b[3]
 def rho(x,n):
  U=filtered(x,n)
  return (time(x,n)**2+sum(.5*W*(filtered(x+j,n)-U)**2 for j,W in [(-1,k),(1,k),(-5,h),(5,h)]))/(2*(.8*e)**2)
 j=0.;face=[]
 for x in range(L):
  j-=(rho(x,1)-rho(x,-1))/8
  face.append(j)
 avg=(face[-1]+face[0])/2-sum(face)/L
 print('flow',L,'rho0 %.9g mean %.9g current %.9g closure %.9g'%(rho(0,0),sum(rho(x,0)for x in range(L))/L,avg,j))
 assert rho(0,0)<1e-24 and abs(avg)>1e-6 and abs(j)<1e-11
for r in (1,2):charged(r)
for L in (100,200,400):flow(L,100/L)
