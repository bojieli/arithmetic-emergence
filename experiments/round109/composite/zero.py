from run import *
def zero(p,N,e):
 # Closed projection for b=0, using the exact parity-averaged log remainder.
 def L(k):return 4*K*math.sin(math.pi*k/N)**2+4*math.sin(5*math.pi*k/N)**2
 def rem(u,x):return .1*((u+x)*math.log1p(x/u) - (u-x)*math.log1p(-x/u)-2*x)
 da,_=modes(p,N,e)
 f2=(p-1)/p**2
 sig=tau*K*e
 j0=-tau*gamma*K*K*e*e/C
 acc=[];cross=[]
 for w in range(N):
  t=math.tau*w/N
  u,v=math.cos(4*t),math.cos(5*t)
  dc=tau*gamma*K*e**2*da*f2*u*u/C
  j=j0*u*v
  source=(2+tau*(.2*math.log(A)-.8-da))*e*f2*u
  rr=0
  for amp,count in [(1-1/p,1),(-1/p,p-1)]:
   rr+=count/p*rem(V,dc+sig*v+(sig*u+j)*amp)
   source+=count/p*tau*amp*rem(A,e*amp*u)
  acc.append(rr)
  lj=j0*(L(1)*math.cos(t)+L(9)*math.cos(9*t))/2
  cross.append(2*j*(4*(1+K)*sig*u*f2-K*source)+f2*sig*u*(j*L(4)+lj))
 own=[20*tau*x for x in harm(acc)]
 extra=[20*tau*gamma*(1-L(k)/C)*v for k,v in zip((3,13),harm(cross))]
 return own,extra,[u+v for u,v in zip(own,extra)]
if __name__=='__main__':
 for p,N,e in [(9,40,10),(15,40,10),(21,40,10),(25,40,10),(9,80,8),(15,80,16),(9,40,2)]:
  print(p,N,e,*[[round(x.real*1e10,5) for x in terms] for terms in zero(p,N,e)])
 for N in [40,80,120,160,200,240]:
  print('N',N,'p25 e12',*[round(x.real*1e10,5) for x in zero(25,N,12)[2]])
