from exact import *
import csv
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def diagnostics(sol):
 r=r0
 y=sol.sol(np.minimum(r/L,sol.x[-1]))
 a,b,u=evaluate(sol,r)
 f=np.array([a,b]);rho=1-u;C=r[-1]*u[-1]
 w=freq(sol)
 dy=(eps*y[3:6]*np.array([[1],[1],[.5]])-np.array([a,b,u]))/np.where(r>0,r,1)
 dy[:,0]=0
 dy[:2,r>=sol.x[-1]*L]=0
 def I(x):return simpson(r*r*x,x=r)
 def E(x):return simpson((r*r*x)[...,:193],x=r[:193])
 G=.5*B*dy[2]**2
 H=.25*(B*dy[:2]**2+(m2[:,None]*rho**2+w[:,None]**2)*f**2)
 V=.5*(m2@f**2)*rho
 T=I(G)+B*C*C/(2*r[-1])
 N=I(f**2)
 Q=.5*w*N
 J=I(H)
 return dict(X=sol.x[-1],knots=sol.x.size,rms=sol.rms_residuals.max(),diff=abs(evaluate(sol,r0)-p0).max(),w0=w[0],w1=w[1],norm0=N[0],norm1=N[1],Q0=Q[0],Q1=Q[1],A0=a[0],A1=b[0],U=u[0],C=C,flux=B*C-I(V),outer0=sol.y[3,-1],outer1=sol.y[4,-1],non=J.sum(),neutral=T,energy=J.sum()+T,check=J.sum()+T-B*C,mode_err=abs(J-Q*w).max(),bound=J.sum()+T-Q@np.sqrt(m2),frac0=E(H)[0]/J[0],frac1=E(H)[1]/J[1],non24=E(H).sum()/J.sum(),all24=(E(H).sum()+E(G))/(J.sum()+T))
if __name__=='__main__':
 p0=np.loadtxt('profile.txt')[:,[2,3,1]].T
 rows=[]
 for X,tol in [(32,1e-7),(44,2e-9),(56,3e-10)]:
  s=equilibrium(X,tol);rows.append(diagnostics(s))
 save('mesh',rows)
