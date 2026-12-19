from orient import *
import adapt
from scipy.linalg import null_space
def certificate(Q,s):
    W=Q-np.diag(s*(Q@s))
    U=null_space(s[None,:])
    return np.linalg.eigvalsh(U.T@W@U)[0]/np.linalg.norm(Q,2)
adapt.helpers.S={**{k:S[k] for k in ['mixed','wave']},**adapt.helpers.S}
for kind in ['mixed','wave','alternating']:
    for gain in ([1.,.64] if kind!='alternating' else [.1,1.25]):
        seq=trajectory(kind,.00625,gain)
        for span,sigma in ([(.25,0),(.25,1e-5)] if kind!='alternating' else [(.25,1e-5),(.45,1e-5)]):
            result=[]
            for i in (range(4) if kind!='alternating' else range(80,92)):
                y,z,target=generate(seq,i,sigma,span)
                if kind=='alternating':
                    *_,s,coef=adapt.alternatives(y)
                else:s=spectral(y)[0];coef=1.
                A=mat(y,coef)
                result.append((all(s==z),certificate(A.T@A,s)))
            hits,margins=np.array(result).T
            print(kind,gain,span,sigma,len(hits),'hits',sum(hits),'certified',sum(margins>1e-9),'false',sum((margins>1e-9)&(hits==0)),'min margin',min(margins),flush=True)
        del seq
