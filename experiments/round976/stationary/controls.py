from predict import *
def control(q):
    b=iso(q,0)
    f=make_interp_spline(T,b,k=7)
    s=np.zeros(len(T))
    for t0,w,h in [(190,.6,70),(357,-1,50),(542,.4,90)]:
        for t,z in [(t0,-w),(t0+120,w)]:
            u=np.clip((T-t)/h+.5,0,1)
            s+=E*z*(h*u**4*(2.5+u*(-3+u))+np.maximum(0,T-t-h*.5))
    assert max(abs(s[707:]))<1e-10
    a=np.stack([ages.read_age(f(T+d*s),q,0)for d in [1,-1]])
    print(q,'zero-area time warp late odd and even',stats((a[0]-a[1])/2),stats(a.mean(0)))
    if Path('fields_'+tag[q]+'_'+mesh+'.npz').exists():
        base=predict(q)
        for d in [.0002,.00005,.000025]:
            alt=predict(q,d=d)
            print(q,'step',d,'even delta',stats(alt[1]-base[1]).round(6))
for q in 'lmp':control(q)
