from matched import *
def check(q,density):
    rest=load(q,3,1.)['0.0']
    t=np.arange(len(rest));idx=t[-89:-8]
    f=make_interp_spline(t,rest,k=15)
    ta=np.arange((len(t)-1)*density+1)/density
    ref=f(ta)
    c=coord(load('l',3,1.)['0.0'])
    cal={q:(phase(ref,'project'),np.column_stack([CubicSpline(t,c)(ta),V.features(ref)[:,1:]]))}
    b=emit(rest,q,cal,coeff)
    def age(z):
        p=emit(z,q,cal,coeff)
        return (CubicSpline(b[:,1],t)(p[idx,1])-idx).mean()*1e6
    for s in (1,2,3):
        d=data(q,s);main=d if s<3 else load(q,3,1.)
        H,_=primitive(t-(3-s)*552,s)
        def read(e,warp):
            z=main if e==1. else d
            x,y=[age(f(t+sign*e*E*H) if warp else z[str(sign*e)]) for sign in [1.,-1.]]
            return np.array([(x-y)/2,(x+y)/2])
        a=read(1.,False);w=read(1.,True)
        print(q,s,density,'age odd/even',a.round(4),'full−scaled half',(a-[2,4]*read(.5,False)).round(4),'warp',w.round(4),'warp full−scaled half',(w-[2,4]*read(.5,True)).round(4))
if __name__=='__main__':
    for d in [1,2,4]:
        for q in 'lmp':check(q,d)
