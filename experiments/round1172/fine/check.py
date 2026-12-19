import numpy as np
h=.5
for v,L in ((0,6000),(.3,6000),(.4,7000)):
    for x in [10,70,100,150,160,200,240,360,4800,L]:
        assert round(x/h)*h==x
    n=(round(4800/h)+1)*(2*round(L/h)+1)
    assert 5*n<2**31
    mem=8*(11*n+8001*(2*round(240/h)+1)*10)
    assert mem<26e9
    t=np.arange(8001)
    z=v*t/h
    c=np.floor(z+.5)
    diff=c-(np.floor(t*round(v*10)/5+.5))
    print(v,n,mem,'rounding deviations from rational tie rule',sum(diff!=0),'max interpolation offset in nodes',abs(c-z).max())
