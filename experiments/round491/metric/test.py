import sys
sys.path.insert(0,'../../round484/cone')
from symmetry import graph
import numpy as np
V,M=graph(25)
m,U=np.linalg.eigh(M)
triples=[(1,1,0),(0,1,2),(2,0,1)]
def experiment(p,h,idx):
    # harmonic polynomial in 3 spatial coordinates
    def background(x):
        a,b,c=x
        H=1+.18*a+.14*b-.22*c+.045*(a*a-b*b)+.012*a*b*c
        return H**(1/(p+1))
    def probe(x):
        a,b,c=x
        return 1+.03*a+.015*c+a*b*c*.02+.02*(a*a+b*b+c*c)+.03*np.sin(.4*a+1.2*b)
    def acc(x,eps):
        def fields(x):
            r=background(x)
            X=r+eps*probe(x)*U[:,idx]/r**2
            g=np.mean(X**2)**.5
            return X,g
        X,g=fields(x)
        div=0; grad=0
        for u in h*np.eye(3):
            xp,gp=fields(x+u);xm,gm=fields(x-u)
            div+=((gp**(2*p)+g**(2*p))*(xp-X)-(g**(2*p)+gm**(2*p))*(X-xm))/(2*h*h)
            grad+=np.mean(((xp-xm)/(2*h))**2)
        return div-p*g**(2*p-2)*X*grad-X*(M@(X*X))/2
    def exact(x):
        a,b,c=x
        return (.12-.03*(.4**2+1.2**2)*np.sin(.4*a+1.2*b))
    errs=[]
    for x in np.array(triples)*.2:
        r=background(x)
        eps=.0005
        delta=(acc(x,eps)-acc(x,-eps))/(2*eps)
        delta2=(acc(x,eps/2)-acc(x,-eps/2))/eps
        measured=r*r*(4*delta2-delta)/3
        target=(r**4*exact(x)-m[idx]*r**2*probe(x))*U[:,idx]
        errs.append(np.linalg.norm(measured-target))
    return max(errs)
print('p h radial, first, second, heavy absolute errors vs candidate')
for p in [2,1]:
    for h in [.2,.1,.05,.025,.0125,.00625]:
        print(p,h,*['%.8g'%experiment(p,h,j) for j in [0,1,3,24]])
print('gaps',m)
