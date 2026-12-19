from drift import *
from scipy.interpolate import CubicSpline
def toC(s,ref,b,model,coord,drift,turns=12):
    curves=[];stop=[]
    for (r,u,y),bb in zip(s,b):
        Y=interp(ref[r],ref['c'],y,16)
        B=interp(ref['l'],ref['c'],u,16)
        U=stamp(B,bb,drift)
        n=np.searchsorted(y,turns*2*np.pi)
        sel=np.arange(y.searchsorted(2*np.pi),n)
        ok=np.isfinite(U)&np.isfinite(Y)
        if coord=='label':
            pred=Y[sel]
            obs=U[sel]
        else:
            pred=interp(ref[r],ref['l'],y[sel],16)
            obs=interp(ref['c'],ref['l'],U[sel],16)
        assert np.isfinite(obs).all()
        A=np.column_stack([np.ones_like(pred),pred,pred**2/480])
        c=np.zeros(3)
        c[:model+1]=np.linalg.lstsq(A[:,:model+1],obs-pred,rcond=None)[0]
        def correct(x):
            return 2*(x-c[0])/(1+c[1]+np.sqrt((1+c[1])**2+c[2]*(x-c[0])/120))
        if coord=='label':
            X=correct(U)
        else:
            X=interp(ref['l'],ref['c'],correct(interp(ref['c'],ref['l'],U,16)),16)
        ok&=np.isfinite(X)
        if not curves:target=X
        curves.append(interp(X[ok],(Y-X)[ok],target,4))
    z=np.array(curves)
    return z[6:]-z[5]-z[1:5]+z[0],target
def main():
    target=targets0();Z=[donor(k)for k in 'lm']
    dense=calibration(Z)
    offset=calibration([CubicSpline(t,z)(np.r_[0,t[1:]-.5])for z in Z])
    rng=np.random.default_rng(934)
    rows=[]
    for j in range(100):
        ids=schedules('drop',rng,j);s=panels(ids);b=draw(rng)
        def append(tag,o):
            rows.append(dict(case=tag,j=j,**score1(o[:2],ids,target)))
        rngD=[rng.normal(size=len(w))for _,w,_ in s]
        for name,m in [('affine',1),('quadratic',2)]:
            d=distort(s,b,name)
            for sigma in [0,1e-6,1e-5]:
                st=[(q,x+sigma*e,y)for (q,x,y),e in zip(d,rngD)]
                for turn in ([6,12,16,20]if not sigma else [12]):
                    append(f'{name}_{sigma}_{turn}',estimate_one(st,m,dense,turn))
                if not sigma:
                    append(name+'_offset',estimate_one(st,m,offset))
                    for coord in ['label','wave']:
                        append(name+'_Cdrift_'+coord,toC(s,dense,b,m,coord,name))
    for k in dict.fromkeys(z['case']for z in rows):
        a=[z for z in rows if z['case']==k]
        print(k,end=' ');show(a)
    store('stress.csv',rows)
if __name__=='__main__':main()
