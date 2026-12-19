"""Only shuffled patches and sample separation enter the reconstruction."""
import numpy as np
def infer(obs,dt,ntrain=256):
 n,m,_,p=obs.shape
 loss=np.mean((obs-obs.mean(axis=1,keepdims=True))**2,axis=(2,3))
 mid=loss.argmin(axis=1)
 z=obs[np.arange(n),mid]
 x=z[:,1]
 y=(obs[:,:,1].sum(1)-3*x)/dt**2
 X=(z[:,::2]-x[:,None,:]).transpose(2,0,1)/.02**2
 # OMP with two dense spatial covariates projected out, known positive
 # degree-four graph coefficients. Solve the bond fit after support selection.
 def reg(lin):
    V=x if lin else x*(1+x/2)
    mask=np.ones_like(x) if lin else 1+x
    Y=(y+mask*V*.5)/mask
    A=X/mask.T[:,:,None]
    T=A[:,:ntrain];B=T.transpose(0,2,1)
    pinv=np.linalg.solve(B@T,B)
    res=Y[:ntrain].T.copy()
    act=np.eye(p,dtype=bool)
    vv=V[:ntrain];norm=(vv*vv).sum(0)**.5
    ids=[]
    for _ in range(4):
        tmp=res-(T@(pinv@res[:,:,None]))[:,:,0]
        score=(tmp@vv)/np.maximum(norm,1e-15)
        score[act]=-np.inf
        j=score.argmax(1)
        act[np.arange(p),j]=True;ids.append(j)
        res-=vv[:,j].T/8
    g=np.asarray(ids).T
    beta=(pinv@res[:,:,None])[:,:,0]
    field=(V[:,g].sum(axis=2)/8-.5*V)*mask
    spatial=(X@beta[:,:,None])[:,:,0].T
    fit=field+spatial
    return np.mean((fit[:ntrain]-y[:ntrain])**2),g,beta,fit
 models=[reg(False),reg(True)]
 chosen=int(models[1][0]<models[0][0]);loss,g,beta,fit=models[chosen]
 err=np.mean((fit[256:]-y[256:])**2)**.5
 return mid,chosen,g,np.sqrt(np.maximum(beta[:,1],0)),err/(np.mean(y[256:]**2)**.5),np.sqrt(loss)
