import numpy as np
A=.009208151015845567
w=70.
v=1/np.sqrt(5)
gamma=1/np.sqrt(1-v*v)
def evaluate(label,case,h=2/3):
 A=.009208151015845567*(1.25**(-.25) if case==1187 else 1)
 a=label*2*np.pi/5
 m=np.sqrt((1-np.cos(a))/4)
 k=0 if not case else m/2
 omega=m*(gamma if case in [1182,1187,1185,1194,1195] else 1)
 d=w/gamma if case in (1185,1194) else w
 u=v if case in (1185,1195) else 0.
 quartic=(1-np.cos(2*a))/256
 norm=A*A*np.pi**1.5*w*w*d
 E=norm*((omega**2+m*m+k*k+1/w**2+(1+u*u)/(2*d*d))/4+quartic*A*A/np.sqrt(8))
 P=norm*(omega*k/2+u/(4*d*d))
 n=int(1000/h)+1; r=np.arange(n)*h
 z=np.arange(1-n,n)*h
 wt=r*2*np.pi*h
 wt[0]=np.pi*h*h/4
 R=lambda r:A*np.exp(-.5*(r/w)**2)
 Z=lambda z:np.exp(-.5*(z/d)**2+1j*k*z)
 def diff(f,x):return (f(x-2*h)-8*f(x-h)+8*f(x+h)-f(x+2*h))/(12*h)
 rr=lambda r:np.sum(wt*abs(r)**2)
 zz=lambda z:h*np.sum(abs(z)**2)
 vel=Z(z)*(u*z/d**2-1j*omega)
 dz=diff(Z,z)
 Ed=(rr(R(r))*(zz(vel)+zz(dz)+m*m*zz(Z(z)))+rr(diff(R,r))*zz(Z(z)))/4+quartic*rr(R(r)**2)*zz(Z(z)**2)
 Pd=-.5*rr(R(r))*h*np.real(np.vdot(vel,dz))
 return E,P,Ed,Pd
if __name__=='__main__':
 print('label case E P E/rest P/E M/rest Ed Pd Md/rest')
 for label in [1,2]:
  rest,_,rest_d,_=evaluate(label,0)
  for case in [0,1174,1182,1187,1185,1194,1195]:
   E,P,Ed,Pd=evaluate(label,case)
   print(label,case,*['%.10f'%x for x in [E,P,E/rest,P/E,np.sqrt(E**2-P**2)/rest,Ed,Pd,np.sqrt(Ed**2-Pd**2)/rest_d]])
   if case==1174:assert abs(Ed-[0,15.748479008338435,41.20926308671823][label])<1e-9
   E,P,Ed,Pd=evaluate(label,case,.1)
   assert abs(Ed/E-1)<1e-6 and abs(Pd-P)<1e-5
