from common import *
from escape import harmonic
def born(p,a,R,w):
    m,u,H=system(p,a)
    e,V=np.linalg.eigh(H[2*a])
    k=np.sqrt(np.maximum(4*w*w-e,0))
    S=V.T@(u*u+.5*H[2*a]@(u*u))
    F=S*np.sqrt(np.pi)*R**3/4*np.exp(-.25*(k*R)**2)
    return 8*np.pi/p*(2*w)*k*F*F,e,S
if __name__=='__main__':
    print('p a C2 (.95) relative numerical error h=.05,.025,.0125 C2(.9),C2(.99), minimum,maximum, wmax, radiating threshold w values (.85-1.1)')
    for p,a in cases():
        R=3.2
        P,e,S=born(p,a,R,.95)
        err=[next(harmonic(p,a,h))[3].sum()/P.sum()-1 for h in [.05,.025,.0125]]
        w=np.linspace(.9,.999,991)
        scan=np.array([born(p,a,R,x)[0].sum() for x in w])
        print(p,a,'%.7g'%P.sum(),np.round(err,7),*[round(float(x),6) for x in (scan[0],scan[900],scan.min(),scan.max(),w[np.argmax(scan)])],np.sqrt(e[(e>1.7**2)&(e<2.2**2)&(abs(S)>1.e-8)])/2)
