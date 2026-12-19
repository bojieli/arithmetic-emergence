from fit import *
rng=np.random.default_rng(4801)
def evaluate(name,T,sigma,truth_candidate,rate=32,actualrate=32,iterations=3):
    L,A,b,J=data(name,T,rate,actualrate)
    wave_ids=[8,9]
    f0,f1,W=bundle('waves',actualrate)
    direct=lambda ids,beta:response(ids,beta,False,actualrate)[...,0]
    if truth_candidate=='weak':
        target=.01*np.linalg.svd(J,full_matrices=False)[2][-1]
        b=direct(L,target)[:,:2*T].ravel()
        f1=direct(wave_ids,target)
    else:target=truth
    y=b+rng.normal(size=b.shape)*sigma
    print('fit',name,T,sigma,truth_candidate,rate,actualrate,'wave signal',*[norm(w) for w in f1-f0])
    pred=A
    beta=0*truth
    for j in range(iterations):
        if j:
            Jraw=response(L,beta,True,rate)[:,:2*T]
            pred=Jraw[...,0].ravel()
            J=Jraw[...,1:].reshape(-1,31)
        beta=ridge(J,sigma)@(y-pred+J@beta)
        waves=response(wave_ids,beta,False,rate)[...,0]
        errs=[norm(e) for e in waves-f1]
        print('step',j+1,'coef',np.linalg.norm(beta-target)/.01,'absolute',*errs,'ratio',*[e/norm(w) for e,w in zip(errs,f1-f0)])
    return beta
if __name__=='__main__':
    for name in ['one','two']:
        for T in [8,16]:
            for sigma in [1e-7,1e-5]:
                evaluate(name,T,sigma,'random')
        evaluate(name,16,1e-5,'weak')
        evaluate(name,16,1e-7,'random',16,16)
        evaluate(name,16,1e-7,'random',16,32)
