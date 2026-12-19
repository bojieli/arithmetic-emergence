from matched import *
def split(s,q):
    a=load(q,3,1.)['0.0']
    d=data(q,s) if s<3 else load(q,3,1.)
    c=coord(load('l',3,1.)['0.0'])
    u=np.arange(len(c));late=u[-89:-8];lo,hi=1811-552*s,1811
    p=phase(a,'project')
    y=np.column_stack([c,V.features(a)[:,1:]])
    inv=CubicSpline(c,u)
    feat=[];ages0=[]
    for sign in [1.,-1.]:
        z=d[str(sign)]
        ref=interp(p,y,phase(z,'project'))
        x=ref[:,0]
        v=(V.features(z)[:,1:]-ref[:,1:])*coeff(q)
        g=v.sum(1)
        dc=-cumulative_trapezoid(v/(1+g[:,None]),x,axis=0,initial=0)
        delta=dc.sum(1)
        corrected=inv(x+delta)
        raw=inv(x)
        scale=inv(x,1)
        np.divide(corrected-raw,delta,out=scale,where=abs(delta)>1e-9)
        effects=dc*scale[:,None]*1e6
        obs=emit(z,q,{q:(p,y)},coeff)
        assert np.max(abs(obs[:,1]-(x+delta)))<1e-8
        ages0.append(1e6*(np.column_stack([raw,corrected])-u[:,None]))
        feat.append(effects)
    x,y=feat
    a,b=ages0
    for label,kind in [('odd',-1),('even',1)]:
        delta=(x+kind*y)/2
        age=(a+kind*b)/2
        cmean=delta[late].mean(0)
        total=age[late].mean(0)
        assert abs(cmean.sum()-(total[1]-total[0]))<.001
        print(s,q,label,'raw corrected',total.round(3),'effects',cmean.round(3),'at clearance',delta[hi].sum().round(3),'after',round(cmean.sum()-delta[hi].sum(),3))
if __name__=='__main__':
    for s in [3,1,2]:
        if s!=3 and not Path(f'delayed_{s}_pure_1.0_0.04.npz').exists():continue
        for q in 'lmp':split(s,q)
