from lock import *
from cal import *
from pathlib import Path
for _,dt,S,v,D,times,k in plans:
 T=round(2*S+D+max(times))+2100
 for w in [.394591845,.407]:
    file=Path(f'{k}_{w}_{D}_{v}_1_{dt}_500_{T}.npz')
    if not file.exists():continue
    z=np.load(file);t=z['t'];F=np.zeros_like(t);G=F.copy()
    for delay in times:
        for i,q in enumerate([1,-2,1]):
            a=t-i*S-delay;b=2*np.pi/D
            F+=q*np.where((a>0)&(a<D),2/D*np.sin(.5*b*a)**2,0)/len(times)
            G+=q*np.where(a>0,np.where(a>D,a-D/2,(.5*a*a+(np.cos(b*a)-1)/b**2)/D),0)/len(times)
    for key in ['track','e150']:
        delta=z[key]-v*G
        gain=-predict(w,90)[2]*v/(2*w)*np.trapezoid(F*delta,t)
        print(k,w,key,'miss during pulse',max(abs(delta[F!=0])),'scalar phase mrad',1000*gain)
