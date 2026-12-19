from config import *
c=sqrt(.04*(25+K))
def peak(y,dist):
 t=max(range(ceil((dist/c-4)*5),floor((dist/c+4)*5)+1),key=y.__getitem__)
 l,m,r=y[t-1:t+2]
 w=(l-r)/(2*(l-2*m+r))
 return .2*(t+w),m+.25*(r-l)*w
def crossing(y,d,a):
 for j in range(floor((d/c-8)*5),ceil((d/c+2)*5)):
  if y[j]<a<=y[j+1]:return .2*(j+(a-y[j])/(y[j+1]-y[j]))
 raise ValueError((max(y),a,d))
def timing(y,reference,d):
 P,H=peak(reference,d);p,h=peak(y,d)
 fixed=crossing(y,d,.5*H)-crossing(reference,d,.5*H)
 relative=crossing(y,d,.5*h)-crossing(reference,d,.5*H)
 w=range(ceil((d/c-5)*5),floor((d/c+5)*5)+1)
 A=[reference[t] for t in w]
 D=[(reference[t+1]-reference[t-1])/.4 for t in w]
 Z=[y[t]-reference[t] for t in w]
 dot=lambda x,y:fsum(u*v for u,v in zip(x,y))
 mu=dot(D,A)/dot(A,A)
 R=[u-mu*v for u,v in zip(D,A)]
 delay=-dot(R,Z)/dot(R,R)
 return dict(peak=p,amplitude=h,peak_shift=p-P,relative_amplitude=h/H-1,fixed=fixed,normalized=relative,fit=delay)
def envelope(d):
 return dict(earliest=ceil((5*d-44)/14),linear=ceil((5*d-44)/5),nominal=d/c)
