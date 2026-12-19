from drift import *
def cv(ref,w,y,q):
    iy=interp(ref[q],ref['l'],y,16)
    cy=interp(ref[q],ref['c'],y,16)
    cw=interp(ref['l'],ref['c'],w,16)
    valid=np.isfinite(iy+cy+cw)
    first=(y>=2*np.pi)&(y<16*np.pi)&valid
    second=(y>=16*np.pi)&(y<24*np.pi)&valid
    full=first|second
    assert sum(first)>4 and sum(second)>3
    out=[]
    for k,(a,b) in enumerate([(iy,w),(cy,cw)]):
        A=np.column_stack([np.ones_like(a),a,a*a/480.])
        for degree in [2,3]:
            result=[]
            for sel,test in [(first,second),(full,full)]:
                c=np.zeros(3)
                c[:degree]=np.linalg.lstsq(A[sel,:degree],(b-a)[sel],rcond=None)[0]
                pred=a[test]+A[test]@c
                if k:pred=interp(ref['c'],ref['l'],pred,16)
                result.append(sum((pred-w[test])**2))
            X=2*(b-c[0])/(1+c[1]+np.sqrt((1+c[1])**2+c[2]*(b-c[0])/120))
            if not k:X=interp(ref['l'],ref['c'],X,16)
            out.append((result[0],sum(full)*np.log(result[1]/sum(full))+degree*np.log(sum(full)),X))
    return np.array([min(range(4),key=lambda j:out[j][m])for m in [0,1]]),[z[-1]for z in out],cy
def main():
    targets=targets0();ref=calibration([donor(k)for k in 'lm']);rng=np.random.default_rng(935)
    rows=[]
    for j in range(100):
        ids=schedules('drop',rng,j);s=panels(ids);b=draw(rng)
        truth=rng.integers(4,size=len(s))
        obs=[]
        for (q,w,y),par,g in zip(s,b,truth):
            x=interp(ref['l'],ref['c'],w,16) if g>=2 else w
            u=stamp(x,par,'quadratic' if g%2 else 'affine')
            if g>=2:u=interp(ref['c'],ref['l'],u,16)
            obs.append((q,u,y,rng.normal(size=len(y))))
        for sigma in [0,1e-6,1e-5]:
            a=[cv(ref,u+sigma*e,y,q) for q,u,y,e in obs]
            for n,method in enumerate(['cv','bic','given']):
                est=truth if n==2 else [v[0][n]for v in a]
                curves=[]
                for i,(_,X,Y) in enumerate(a):
                    x=X[est[i]]
                    good=np.isfinite(x+Y)
                    if not i:goal=x
                    curves.append(interp(x[good],(Y-x)[good],goal,4))
                v=np.array(curves);z=v[6:]-v[5]-v[1:5]+v[0]
                rows.append(dict(method=method,j=j,sigma=sigma,correct=sum(np.array(est)==truth),**scores(z,[goal],ids[0],targets)))
    store('family.csv',rows)
    for m in ['cv','bic','given']:
        for sigma in [0,1e-6,1e-5]:
            sub=[z for z in rows if z['method']==m and z['sigma']==sigma]
            print(m,sigma,sum(z['correct']for z in sub),end=' ');show(sub)
if __name__=='__main__':main()
