import numpy as np
def trial(N,f,A,dt):
 f=np.array(f)
 x,y,z=np.indices((N,5,5)).reshape(3,-1)
 def I(a,b,c):return ((a%N)*5+b%5)*5+c%5
 nbr=[I(x+h,y,z) for h in [1,-1,3,-3]]+[I(x,y+h,z+h*f[x%5]) for h in [1,-1]]
 q=np.zeros(len(x));q[0]=A;v=q*0;r=[]
 for i in range(round(50/dt)+1):
  r.append(q[0]/A)
  F=q+.5*q*q
  M=(4*F-.5*sum(F[j] for j in nbr[:4])-sum(F[j] for j in nbr[4:]))/8
  t=2*q-np.roll(q,125)-np.roll(q,-125)
  G=t/25+(2*t-np.roll(t,125)-np.roll(t,-125))/300
  v-=dt*(.5 if i==0 else 1)*((1+q)*M+G)
  q+=dt*v
 return np.array(r)
for N in [10,15,20,40,80]:
 for dt in [.2,.1]:
  for amp in [.08,.04,.02,.01]:
   a,b=[trial(N,f,amp,dt) for f in [[0,1,2,3,4],[0,1,3,2,4]]]
   print(N,dt,amp,np.max(abs(a-b)),np.argmax(abs(a-b))*dt)
