from common import *
from scipy.special import jv
a=T.mean();z=(T*T).mean()
print('A variance, upper contrast speed harmonic',a,z-a*a,1/(1/np.sqrt(T)).mean())
for k in range(4):
    p=build(k)
    h=period/p.shape[1];n=p.shape[1]
    if n<4:continue
    vals=[]
    for i in range(125):
        b=T[p,i]
        F=sum(x+np.roll(x,1,axis=2-j)for j,x in enumerate(b))
        vals.append([b.mean(),(F*F).mean(),(b*b).mean()])
    v=np.array(vals)
    print(n,'trace moment ratio, plateau lower, one-frequency drift bound',
          (v[:,1].mean()+6*z)/(6*a)**2,1+z/(6*a*a),(a-.96110**2)*2)
# staggered plane wave per label, mean first and second scaled frequency moments at each phase
for phi in [.01,.5,np.pi/2,np.pi]:
    g=4*np.sin(phi/2)**2
    print('phi g sqrt lower spectral variance',phi,g,np.sqrt(max(0,(1.0071322*(-1)+4*(z-a*a))*g**2/4+.9384668*np.sin(phi)**2)))
for s in [1.01,1.1,1.5,2.]:
    y=np.arccosh(s)
    print('speed / cone',s,'distance lattice 256 exponential amplitude bound',np.exp(-512*(y-np.tanh(y))),'exact homogeneous',abs(jv(512,512/s)))
