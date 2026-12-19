from scipy.integrate import solve_ivp
import numpy as np
B=.95; c=np.sqrt(B);mu=.9045084971874737
for r in (.5,.8):
 def ray(t,state):
  x,k=state
  a=np.sqrt(3)*(x-c*t)
  s=.5*np.cos(a)
  d=12*np.sin(k/2)**2
  tr=r*r+(B+mu*s*s)*d
  disc=np.sqrt(tr**2-4*B*d*r*r)
  w=np.sqrt(.5*(tr+disc))
  wd=((B+mu*s*s)*w*w-B*r*r)/(2*w*disc)
  ws=mu*s*d*w/disc
  return [wd*6*np.sin(k)/np.sqrt(3),ws*.5*np.sin(a)]
 init=[0,.5915727113446468]
 sol=solve_ivp(ray,[0,1],init,rtol=1e-12,atol=1e-14)
 print(r,'initial v',ray(0,init)[0],'final x,k',*sol.y[:,-1],'final v',ray(1,sol.y[:,-1])[0])
