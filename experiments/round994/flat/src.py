import sys
from pathlib import Path
sys.path.insert(0,'../../round941/intrinsic')
from integrate import *
T=np.arange(2185)
E=.0031655
def trace(q,s):
    file=f'../../round984/stretch/{"s" if s==3 else "d"}{s}_fields_{V.tags[q]}_1.0_0.0625_4.npz'
    return np.load(file)
def derivative(z,q):
    unit=np.exp(4j*np.pi*np.arange(5)/5)/5
    Z=z.reshape(len(z),25,5)@unit
    phi=np.imag(Z[0].conj()[:,None]*unit[None,:]/(Z@Z[0].conj())[:,None,None])
    # directional derivative of scalar feature combination, 125 simultaneous coordinate batches
    b=coeff(q)
    a=(1+z.reshape(len(z),25,5))/(1+z.mean(1))[:,None,None]
    u=a.mean(2);u-=u.mean(1,keepdims=True)
    k=a@unit;v=np.exp(2j*np.pi*np.arange(5)/5)/5;j=a@v
    m=np.linalg.norm(k,axis=1);m2=m*m
    grad=b[0]*u[:,:,None]/(5*np.linalg.norm(u,axis=1)[:,None,None])
    grad=grad+b[1]*np.real(k.conj()[:,:,None]*unit)/m[:,None,None]
    grad+=b[2]*np.real(j.conj()[:,:,None]*v)/np.linalg.norm(j,axis=1)[:,None,None]
    r=(k*k).sum(1)/m2
    g=2*(k*r.conj()[:,None]/abs(r)[:,None]-k.conj()*abs(r)[:,None])/m2[:,None]
    grad+=b[3]*np.real(g[:,:,None]*unit)
    w=(abs(k)**4).sum(1)/m2**2
    g=4*k.conj()*(abs(k)**2/m2[:,None]-w[:,None])/m2[:,None]
    grad+=b[4]*np.real(g[:,:,None]*unit)
    grad=(grad-(grad*a).mean((1,2))[:,None,None])/(1+z.mean(1))[:,None,None]
    return phi.reshape(len(z),125),grad.reshape(len(z),125)
def source(q):
    z=trace(q,3)['a'];p=phase(z,'project');c=coord(trace('l',3)['a'])
    fields=np.column_stack([c,V.features(z)[:,1:]@coeff(q)])
    def slopes(side):
        # differentiate Lagrange basis at the calibration knots
        j=np.arange(len(z))
        ix=(j+side).clip(8,len(z)-8)[:,None]+np.arange(-8,8)
        xi=p[ix];delta=xi[:,:,None]-xi[:,None,:]
        k=np.arange(16);delta[:,k,k]=1
        w=1/np.prod(delta,axis=2)
        w=w/w[j,j-ix[:,0]][:,None]
        d=p[:,None]-xi
        W=w/np.where(d==0,1,d)
        return np.einsum('ij,ijk->ik',W,fields[ix]-fields[:,None,:])
    u,v=(slopes(0)+slopes(1)).T*.5
    pgrad,fg=derivative(z,q)
    dt=CubicSpline(c,T)(c,1)
    weights=dt*((T>=2096)&(T<=2176))/81
    cost=weights[:,None]*u[:,None]*pgrad
    z2=np.diff(c)*np.cumsum(weights[::-1])[::-1][1:]*.5
    accum=(np.r_[0,z2]+np.r_[z2,0])[:,None]
    out=np.stack([cost,cost-accum*(fg-v[:,None]*pgrad)])
    out[:,0]=0
    for s in []:
        r=trace(q,s)['p']
        print(q,s,np.einsum('ijk,jk->i',out,r)*E*1e6,flush=True)
    return out[1,:2177]-out[0,:2177]

if __name__=='__main__':
    for q in 'lmp':
        obs=[]
        for i in range(5):
            coeff=lambda q: np.eye(5)[i]
            obs.append(source(q))
        np.save('obs_'+q+'.npy',obs)
