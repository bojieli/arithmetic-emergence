from common import *
def test(p,a):
    E,V=np.linalg.eigh(M(p,a))
    m=E[0]**.5
    E2,W=np.linalg.eigh(M(p,2*a)/m**2)
    for kind in ['low','single','multi']:
        if kind=='low':u=V[:,0]
        if kind=='single':u=V[:,:a]@V[0,:a]
        if kind=='multi':u=V[:,:a]@V[:,:a].sum(axis=0)
        u=u*np.sqrt(p/(u@u))
        rms4=np.mean(u**4)
        R=3.2;w=.95
        k=np.sqrt(np.maximum((2*w)**2-E2,0))
        Hu=M(p,a)@u/(m*m)
        S=W.T@(u*Hu+M(p,2*a)@(u*u)/(2*m*m))
        F=S*np.sqrt(np.pi)*R**3/4*np.exp(-.25*(k*R)**2)
        C=8*np.pi/p*(2*w)*(k@(F*F))
        Eparent=np.pi**1.5*R**3*(u@Hu/p+w**2+1.5/R**2) # coefficient A²
        peak2=max(u*u)
        print(p,a,kind,'%.6g %.6g %.6g %.6g %.6g %.6g %.6g %.6g %.6g'%((E[a-1]-E[0])/E[0],E2[0]**.5,peak2,rms4,rms4/peak2,((W[:,:2*a].T@(u*u))**2).sum()/p/rms4,C,C/Eparent,C/Eparent/peak2))
if __name__=='__main__':
    print('p a kind relative bandwidth gap ratio peak² RMS4 RMS4/peak² groundweight C2 C2/Eparent C2/Eparent/peak²')
    for a in [1,2]:
        for p in [5,7,11,13,23,47,97,193,389]:
            test(p,a)
    w=.95;R=3.2;k=np.sqrt(4*w*w-2)
    print('oscillator limit C2/Eparent/peak²',8*np.pi*(2*w)*k*4*np.pi*R**6/16*np.exp(-.5*(k*R)**2)/np.sqrt(2)/(np.pi**1.5*R**3*(1+w**2+1.5/R**2)))
