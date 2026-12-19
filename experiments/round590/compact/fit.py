from identify import *
from scipy.optimize import minimize_scalar
from scipy.interpolate import CubicSpline
p={**paths,270:Path('../../round583/continuous')}
grid=np.array(sorted(p))
models=list(zip(*(model(p[k]) for k in grid)))
def interpolate(idx):
 d=grid[idx]
 def scaled(X):
    x=np.stack(X)[idx]
    return CubicSpline(np.log(d),x*(d**3).reshape((-1,)+(1,)*(x.ndim-1)),axis=0)
 funcs=list(map(scaled,models))
 return lambda q:tuple(fn(np.log(q))/q**3 for fn in funcs)
def run():
 data=np.load('blind.npz')['raw']
 for typ,idx in [('compact4',[0,1,2,3]),('compact3',[0,2,3])]:
    predict=interpolate(idx)
    for mode in ['direct','slope','even','short']:
        for i in range(5):
            obs=data[...,i]
            def loss(q):return discrepancy(predict(q),obs,mode)[0]
            opt=minimize_scalar(loss,method='bounded',bounds=(250.,305.))
            assert opt.success
            print(typ+'_'+mode,i,opt.x,*fit(obs,*predict(opt.x),.68,.92,slice(None),False),opt.fun)
if __name__=='__main__':run()
