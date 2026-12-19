import numpy as np
from scipy.integrate import simpson
def predict(w,R0=50):
    d=np.load(f'native_{w}_4.npz')
    X,P,r=d['X'],d['P'],d['r']
    S=X**2
    V=4*S-np.roll(S,1,1)-np.roll(S,-1,1)
    for i in range(5):V[:,i]-=np.roll(S[:,i],i,1)+np.roll(S[:,i],-i,1)
    dr=lambda a:np.gradient(a,r,axis=0,edge_order=2)
    avg=lambda a:a.mean(axis=(1,2))
    integ=lambda f:simpson(f*4*np.pi*r*r,x=r)
    Xp=X-X.mean(axis=-1,keepdims=True)
    W=np.cos(np.pi/2*np.clip((r-R0)/30,0,1))**2
    a=integ(-W*r/3*avg(Xp*dr(Xp)))
    E=integ(.5*avg(P**2+dr(X)**2)+avg(S*V)/64)+2*np.pi*r[-1]*(1-X[-1].mean())**2
    return E,a,E/a
if __name__=='__main__':
    for w in [.394591845,.407]:
        for R in [50,90]:print(w,R,predict(w,R))
