import math as m,json
# energies and mass divided by 2pi^2
I=-sum(m.comb(4,k)*(-1)**k*k*k*m.log(k)for k in range(1,5))/4
def trial(f):
 N=16*f; A=2*N; B=N*N/8; C=(N/2)**4*I/4
 t=A/B; z=B*(1-t)/(2*C*t**3)
 T=A*z;G=B*z*t*t;U=C*t**4*z*z;Q=2*B*z*t
 E=T+G+U-Q
 H11=2*U;H22=2*G+12*U;H12=4*U
 assert E<0 and H11*H22>H12**2 and abs(2*T-2*G-4*U)<1e-11
 return dict(f=f,M=N,R=1/m.sqrt(z),T=T,G=G,U=U,Q=Q,E=E,amplitude=t,mu=(T-Q)/N,curvature=H11-H12**2/H22)
if __name__=='__main__':
 print(I)
 for f in [1.02,1.2,2,4]:print(trial(f))
