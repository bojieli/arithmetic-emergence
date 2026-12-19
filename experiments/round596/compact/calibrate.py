from infer import *
import json
def train(rounds=(563,566,572,579,590)):
    ds=[];resids=[]
    for j in rounds:
        base=Path(f'../../round{j}/compact')
        obs=np.load(base/'blind.npz')['raw']
        for i,s in enumerate(json.loads((base/'sealed.json').read_text())['cases']):
            d=s.get('distance',290 if j==572 else 260)
            left,right=[complex(*s[k]) for k in ['left','right']]
            b,X=affine(p4(d))
            u,v=feats((left+right)/2,(right-left)/2)
            resids.append(obs[...,i]-b-X@np.r_[u[1:],v])
            ds.append(d)
    design=lambda d:np.array([1.,(d-275)/15,((d-275)/15)**2])
    co=np.linalg.pinv(np.array([design(d) for d in ds]))@np.array(resids).reshape(len(ds),-1)
    return lambda d:(design(d)@co).reshape(681,2,2)
def infer_cal(data,rounds):
    corr=train(rounds)
    times=align(data)
    for i in range(5):
        obs=data[...,i]
        best=np.argsort(times[:,i])[:5]
        for mode in ['direct','slope']:
            def solve(t):
                def res(q):
                    b,x=affine(crop(q,t))
                    b+=corr(q)[t:t+361]
                    r=representation(obs,mode).ravel()
                    A=representation(np.concatenate((b[...,None],x),axis=-1),mode).reshape(-1,9)
                    coef=np.linalg.lstsq(A,r,rcond=None)[0]
                    return np.linalg.norm(r-A@coef)/np.sqrt(len(r)),coef[0]
                opt=minimize_scalar(lambda q:res(q)[0],method='bounded',bounds=(250.,305.))
                return opt.fun,t,opt.x,res(opt.x)[1]
            opts=sorted(solve(t) for t in best)
            loss,t,q,g=opts[0]
            a,b,bias,y,norm,smin=fit(obs/g-corr(q)[t:t+361],*crop(q,t),.68,.92,slice(None),False)
            yield ['prior_'+mode,i,q,a,b,bias,y,t+400,g,loss,opts[1][0],norm,smin]
if __name__=='__main__':
    for row in infer_cal(np.load('blind.npz')['raw'],[563,566,572,579,590]):print(*row)
