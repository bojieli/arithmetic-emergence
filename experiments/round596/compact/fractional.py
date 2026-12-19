from calibrate import *
def design(q,corr):
    b,x=affine(p4(q))
    b+=corr(q)
    return np.concatenate((b[...,None],x),axis=-1)
class Clock:
 def __init__(self,corr):
    self.corr=corr
    self.grid=np.arange(361)-180
    self.basis=CubicSpline(np.arange(681),np.stack([design(q,corr) for q in grid],axis=-1))
    # cubic of q applied directly to affine displacement series
    self.weights=CubicSpline(grid,np.eye(4))
 def solve(self,y):
    def calc(p):
        center,stretch,D=p[:3]
        A=np.einsum('ijklq,q->ijkl',self.basis(center+(1+stretch/180)*self.grid),self.weights(D))
        a=A.reshape(-1,9)
        if len(p)==3:coef=np.linalg.lstsq(a,y.ravel(),rcond=None)[0]
        else:
            e,o=feats(complex(*p[4:6]),complex(*p[6:8]))
            coef=p[3]*np.r_[e,o]
        return (a@coef-y.ravel())*1e7,coef
    scores=align(np.repeat(y[...,None],5,axis=3))[:,0]
    opts=[]
    for k in np.argsort(scores)[:5]:
        guess=np.array([k+180.,0.,275.])
        r=least_squares(lambda p:calc(p)[0],guess,bounds=([k+178,-2,250],[k+182,2,305]),max_nfev=20)
        v=calc(r.x)[1]
        opts.append((r.cost,r.x,v))
    opts.sort(key=lambda o:o[0])
    cost,x,v=opts[0]
    ini=np.r_[x,v[0],v[[1,2,5,6]]/v[0]]
    r=least_squares(lambda p:calc(p)[0],ini,max_nfev=20)
    center,stretch,D,g=r.x[:4]
    u,w=complex(*r.x[4:6]),complex(*r.x[6:])
    c=p4(D)[2]
    rate=feats(u,w)[0]@c
    return center-180-stretch,stretch/180,D,g,u-w,u+w,rate-c[0],rate
if __name__=='__main__':
    c=Clock(train([563,566,572,579]))
    f=Path('../../round590/compact')
    data=np.load(f/'blind.npz')['raw']
    labels=json.load(open(f/'sealed.json'))['cases']
    rates=[float(p['trueY']) for p in csv.DictReader(open(f/'scores.csv')) if p['mode']=='primary']
    for k,p in enumerate(labels):
        spline=CubicSpline(np.arange(681),data[...,k])
        a,b=complex(*p['left']),complex(*p['right'])
        for t,r in [(60.1,0),(11.46,.001),(109.77,-.002)]:
            y=spline(t+(1+r)*np.arange(361))
            T,R,D,g,L,B,bias,rate=c.solve(y)
            print(k,t,r,T-t,(R-r)*1e6,D-p['distance'],g-1,max(abs(L-a),abs(B-b)),rate-rates[k],flush=True)
