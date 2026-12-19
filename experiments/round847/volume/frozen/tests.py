from score import *
from numpy.testing import assert_allclose
def ideal(v,rest,omega,k):
    # Same physical field at every cell, evaluated as float32 as in archive.
    z=np.arange(-360,361)*.5
    out=np.empty((241,125,len(z)),np.float32)
    for n in t:
        phase=omega*n-k*z
        out[n]=V[:,0,None]*np.cos(phase)+V[:,1,None]*np.sin(phase)
    return out
def tracks(bank,v,bias):
    out={}
    for key,dv in zip(columns,bias):
        c=(v+dv)*t if v else np.zeros_like(t)
        x=sample(bank,c)
        p,diag=phase(x)
        assert diag['valid']
        out[key]=(c,p,diag)
    return out
def test():
    w=.407
    v=.4435
    beta=predict(v);g=1/beta
    bias=np.array([0.,-.002,-.001,-.0005,.0005,.001,.002,-.0015,.0015])
    rst=tracks(ideal(0,True,w,0),0,bias)
    expected=w*v*g/U**2
    print('analytical phase gradient magnitude',expected)
    for name,k in [('cancel',expected),('noGradient',0),('wrongSign',-expected)]:
        frequency=w*beta+v*k
        moving=tracks(ideal(v,False,frequency,k),v,bias)
        rows=list(analyze('.48',moving,rst,40,200))
        ratios=[r['ratio']for r in rows]
        assert_allclose(ratios,beta-bias*k/w,rtol=0,atol=5e-8)
        result=next(spread(rows,40,200,'.48'))
        print(name,result)
        if name=='cancel':
            assert result['remaining']<.01
            assert max(abs(r['linearErr'])for r in rows)<5e-8
        if name=='noGradient':assert abs(result['remaining']-1)<1e-6
        if name=='wrongSign':assert abs(result['remaining']-2)<1e-3
    # Half-grid displacements and f4 precision.
    z=np.arange(-360,361)*.5
    xs=np.linspace(-150,150,len(t))+.091
    y=np.broadcast_to(((z/160)**5)[None,None,:],(241,125,len(z)))
    assert_allclose(sample(y,xs)[:,0],(xs/160)**5,atol=2e-15)
    assert_allclose(anchor()['sqrt'],1.0012166470826571,rtol=0,atol=1e-9)
    print('passed')
if __name__=='__main__':test()
