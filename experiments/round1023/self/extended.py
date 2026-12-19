# Compare center with receiving scalar on smooth positive carrier-intensity weight.
import numpy as np
src=open('model.py').read().split('if __name__')[0]
src=src.replace('K=-.5*(rr**2)*inv(u/w**3)','''power=((H[:,1,lookup]**2+H[:,2,lookup]**2)).mean(1)
    density=power*rr**2
    density/=np.trapezoid(density,rr)
    mass=integ(density,rr,initial=0)
    factor=mass+rr*inv(density/w)
    K=-.5*(rr**2)*inv(mass*u/w**3)''').replace('P=inv(P)','P=inv(P*factor[:,None,None])')
exec(src)
for tag in ['pure','mixed','weak']:
    k=kernel(tag)
    for n in ([969,990,985,1014] if tag=='pure' else [969]):
        ans=evaluate(n,k)
        print(tag,n,*ans,'net',sum(ans),flush=True)
