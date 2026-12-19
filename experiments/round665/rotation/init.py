import sys,csv
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round649/formation')
from run import A,M,idx,w,coeff,launch,m
from scipy.stats import rankdata
mu=m*m
def dense(k):
    Z=np.repeat(np.eye(25),5,axis=0)*np.exp(2j*np.pi*k*np.arange(125)[:,None]/5)/np.sqrt(5)
    return Z.conj().T@M@Z
D=dense(0).real;B=dense(4)
I=np.eye(25)
G=D+2*mu*I
H=B/2+mu*I
K=.5*(D-G@np.linalg.pinv(D)@G)
Q=-np.linalg.solve(B-4*mu*I,H)
L=B/4+H@Q
U=A[:,::5].T/np.sqrt(2)
assert np.max(abs(dense(2)@U-mu*U))<1.e-12
assert np.max(abs(U.conj().T@U-12.5*np.eye(5)))<1.e-12
lam,V=np.linalg.eigh(B)
near=V[:,np.isclose(abs(lam-4*mu),min(abs(lam-4*mu)))]
x,y=np.unravel_index(np.arange(25),(5,5))
ref=U@(coeff/np.linalg.norm(coeff))
orbit=np.array([ref[(x+i)%5*5+(y+j)%5]*np.exp(4j*np.pi*i*y/5) for i in range(5) for j in range(5)])
assert np.max(abs(dense(2)@orbit.T-mu*orbit.T))<1.e-12
def calculate(c):
    a=U@c;b=abs(a)**2;g=a*a
    E=(b@K@b+np.vdot(g,L@g)).real/25
    grad=4*U.conj().T@(a*(K@b)+a.conj()*(L@g))/25
    grad-=c*np.vdot(c,grad)
    raw=(.5*b@D@b+np.vdot(g,B@g).real/4)/25
    return [E,max(abs(orbit.conj()@a)**2)/12.5**2,np.linalg.norm(grad),np.linalg.norm(near.conj().T@H@g)**2/25,raw,np.linalg.norm(Q@g)**2/25]
assert abs(calculate(np.eye(5)[0])[0]-.44503735735)<1.e-8
assert abs(calculate(coeff/np.linalg.norm(coeff))[0]-.09933901668)<1.e-8
def orientation(seed):
    rng=np.random.default_rng(seed)
    c=rng.normal(size=5)+1j*rng.normal(size=5)
    return c/np.linalg.norm(c)
def main():
    seeds=list(range(66501,66517))
    vals=np.array([calculate(orientation(s)) for s in seeds])
    ranks=rankdata(vals*np.array([1,-1,1,1,1,1]),axis=0)
    ranks=np.column_stack((ranks,rankdata(ranks.mean(1))))
    names=['quartic','overlap','gradient','drive','bare','second','ensemble']
    r=np.arange(801)
    noise=1e-5*np.random.default_rng(649).normal(size=(2,125,1))*np.array([1.,.4])[:,None,None]*np.exp(-r*r/288)*r
    with open('prediction.csv','w') as f:
        write=csv.writer(f,lineterminator='\n').writerow
        write(['case',*names[:-1],*['rank_'+n for n in names]])
        for i in np.argsort(vals[:,0]):
            seed=seeds[i];case='random'+str(seed)
            write([case,*vals[i],*ranks[i]])
            X=launch('random',70,14,1,seed=seed,noise=0)+noise
            with open(case+'_1e-05.bin','wb') as out:
                idx.tofile(out);w.tofile(out);X.tofile(out)
if __name__=='__main__':main()
