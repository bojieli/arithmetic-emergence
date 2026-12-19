from orient import *
import helpers
a,p=S['mixed']
sign=np.repeat((-1.)**np.arange(20),625)
rng=np.random.default_rng(54802)
helpers.S={'alternating':(1+(a-1)*sign,p*sign),'white':(1+.15*rng.normal(size=12500),.05*rng.normal(size=12500))}
def signs(z):return np.where(z*z[0]>=0,1,-1)
def eig(Q):return signs(np.linalg.eigh(Q)[1][:,0])
def alternatives(y):
    A=mat(y,0)
    B=mat(y,1)-A
    H=A.T@A;K=B.T@B;C=A.T@B
    local=eig(H+C+C.T+K)
    joint=signs(np.linalg.eigh(np.block([[H,C],[C.T,K]]))[1][:20,0])
    projection=eig(H-C@np.linalg.pinv(K)@C.T)
    best=np.inf
    for gain in np.arange(21)/10:
        s=eig(H+gain*(C+C.T)+gain*gain*K)
        f=np.clip(-(s@C@s)/(s@K@s),0,2)
        r=s@(H+f*(C+C.T)+f*f*K)@s
        if r<best:best,z,seed=r,s,f
    return local,joint,projection,z,seed
if __name__=='__main__':
    for kind in ['alternating','white']:
        for gain in [.1,.4,.83,1.25]:
            seq=trajectory(kind,.00625,gain)
            errors=[];init=[]
            for i in range(80,92):
                y,z,target=generate(seq,i,1e-5,.25)
                *xs,seed=alternatives(y)
                errors.append([sum(s!=z) for s in xs]);init.append(seed)
                if gain==.1 and i<82:
                    try:
                        o,fac,rank,rms=estimate(y,xs[-1])
                        print('fit',kind,i,np.percentile(abs(o-target),95,axis=1),fac,rank,rms)
                    except ValueError:print('fit failed overlap',kind,i)
            print(kind,gain,'exact',np.sum(np.array(errors)==0,0),'errors',np.sum(errors,0),'seed',min(init),max(init),flush=True)
            del seq
