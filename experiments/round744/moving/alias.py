from init import *
from scipy.interpolate import lagrange
def sample(a,h):
 n=a.shape[-1]
 z=(np.arange(n)-n//2)*h
 p=(abs(a)**2).sum(axis=0)
 center=z@p/p.sum()
 k=np.searchsorted(z,center)-1
 v=np.arange(k-2,k+4)
 weights=np.array([np.prod((center-z[v[v!=j]])/(z[j]-z[v[v!=j]])) for j in v])
 return center,a[:,v]@weights
d=np.load('../../round494/moving/weak.npz')
x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
lookup=np.searchsorted(i[i<=opp],np.minimum(i,opp))
_,medium=data('tour')
for mode in ['rest','boost','kick']:
 for h in [.08,.04,.02,.01]:
    z=h*np.arange(-round(200/h),round(200/h)+1)
    chi=corrector(medium)[np.arange(-(len(z)//2),len(z)//2+1)%125].T
    gamma=2/np.sqrt(3) if mode=='boost' else 1.
    k=d['w']/c*({'rest':0.,'boost':gamma/2,'kick':.55}[mode])
    angle=4*np.pi*np.arange(5)/5
    A=d['A']; index=abs(z)*gamma/c/.02
    u=index.astype(int); f=index-u
    proj=np.empty((25,len(z)),complex)
    for m,l in enumerate(lookup):
        def amp(j):return A[u,j,l]*(1-f)+A[u+1,j,l]*f
        q=np.broadcast_to(amp(0),(5,len(z))).copy()
        for j in range(1,5):
            q+=2*((amp(2*j-1)+1j*amp(2*j))*np.exp(1j*j*(angle[:,None]+k*z))).real
        q+=chi[m*5:m*5+5]*np.gradient(q,axis=-1)
        proj[m]=np.einsum('ij,i->j',q,np.exp(1j*angle))/5
    skip=int(np.floor(.5/h+.5));s=(len(z)//2)%skip
    a,b=sample(proj,h)
    e,g=sample(proj[:,s::skip],h*skip)
    print(mode,h,skip,'tap bias in center, norm, phase',e-a,np.linalg.norm(g)/np.linalg.norm(b)-1,np.angle(np.vdot(b,g)))
