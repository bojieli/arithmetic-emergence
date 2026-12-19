from pump import *
C=12*(1+K);gamma=.001
g=[2/a,2/b,2/b,2/a]
G6=sum(t**6 for t in g)/4
z=sum(1/(g[i]*g[(i+1)%4]) for i in range(4))/4
src=[0.]*4;peak=0
for P,A in pumps:
 l=L(P);u=floquet(l)[1]
 peak+=2*A*max(map(abs,u))
 for i,t in enumerate(u):src[i]+=2*gamma*A*A*l*(1-l/C)**2*abs(t)**2
j=sum(u*v for u,v in zip(g,src))/4
with open('backreaction.txt','w')as out:
 print('amplitude_ratio peak_bound averaged_source mean_quadratic_coefficient ticks_to_0.01 projected_mean_at_262144 sextic_balance',file=out)
 for ratio in (1,.1,.01):
  J=j*ratio*ratio
  B=.5*h*h*z*J
  print(ratio,ratio*peak,J,B,sqrt(.01/B),B*262144**2,(J/G6)**.2,file=out)
