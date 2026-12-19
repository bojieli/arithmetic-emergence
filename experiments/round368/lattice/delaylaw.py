from hold import pairs
from analyze import *
rows=[]
for R,N,M,T,a,h,reuse in [(16,230,420,360,1,.25,True),(20,280,610,516,1,.25,True)]+pairs:
 d=np.fromfile(f'profile{R}.bin');m,A,B=d[:3];n=int(d[8]);r=np.arange(1,n)*.01;psi=d[10:9+n]
 alpha=a*a*m*A/(4*np.pi)
 moment=(4*np.pi*.01/A)*np.sum((psi*r)**2*np.log(r/R))
 est=3*alpha*(1+np.log(N/(2*R))-moment)
 rows.append(dict(R=R,N=N,M=M,a=a,h=h,alpha=alpha,moment=moment,predicted=est))
 print(R,N,a,alpha,moment,est)
write(rows,'delaylaw.csv')
