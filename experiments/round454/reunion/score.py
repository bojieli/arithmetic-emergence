from run import jobs,name,mass
import numpy as np,csv
link={1:.9998882380885781,.5:.9999929715854197,.25:.9999995600437481}
with open('metrics.csv','w') as out:
 w=csv.writer(out)
 w.writerow('l h dt T width L a loops ok endpoint peak minAmp maxWidth dQ maxJump dE rate proper linkError properError restCalError fixedOriginError phaseResidual'.split())
 for job in jobs():
  l,h,dt,T,b,L,a,n=job
  if not a:continue
  data=np.loadtxt(name(job),skiprows=1).T
  rest=np.loadtxt(name((l,h,dt,T,b,L,0,1)),skiprows=1).T
  t,x,ph,shift,amp,Q,width,E,A,jump=data
  v=np.diff(x)/dt
  tau=dt*np.sqrt(1-v*v).sum()
  tlink=dt*np.sqrt(1-(v/link[h])**2).sum()
  phi=ph[-1]
  r=rest[2,-1]
  residual=phi-np.interp(tau,t,rest[2])
  peak=max(abs(x))/b
  ok=abs(x[-1])<.01*b and peak>2 and min(amp)>.5 and max(width)<1.5*width[0] and max(abs(Q-1))<1.e-7 and max(jump)<np.pi
  w.writerow([*job,int(ok),x[-1],peak,min(amp),max(width)/width[0],max(abs(Q-1)),max(jump),E[-1]/E[0]-1,phi/r,tau/T,phi/r-tlink/T,phi/r-tau/T,residual/r,(phi-shift[-1])/r-tau/T,residual])
