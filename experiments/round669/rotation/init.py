from laws import *
r=np.arange(801)
noise=1e-5*np.random.default_rng(649).normal(size=(2,125,1))*np.array([1.,.4])[:,None,None]*np.exp(-r*r/288)
def prepare(law,name):
    Y=dirs[name]@basis[law]
    Y/=np.linalg.norm(Y)/np.sqrt(125)
    e=np.exp(-.5*(r/70)**2)
    return np.stack([Y.real[:,None]*e,m*Y.imag[:,None]*e])
def energy(law,X):
    x,v=X
    b=x*(2+x)
    d=4*np.pi*r*r*(.5*(v*v+(x*r/70**2)**2)+b*(laws[law]@b)/8).mean(0)
    return (4*d[1::2].sum()+2*d[2:-1:2].sum())/3
def header(law):
    if law=='n':
        ids=np.pad(idx,((0,0),(0,26))).astype('i')
        wt=np.pad(w,(0,26))
    else:
        T=laws[law]
        ids=np.stack([np.roll(np.arange(125).reshape(5,5,5),tuple(p),(0,1,2)).ravel()[np.flatnonzero(abs(T[0])>1e-12)] for p in -np.indices((5,5,5)).reshape(3,-1).T]).astype('i')
        wt=T[0,ids[0]]
    assert ids.shape==(125,31) and wt.shape==(31,)
    check=np.zeros_like(laws[law])
    np.add.at(check,(np.arange(125)[:,None],ids),wt)
    assert abs(check-laws[law]).max()<1e-12
    return ids,wt
def write(law,name,amp,f):
    X=prepare(law,name)*amp
    ids,wt=header(law)
    with open(f+'_1e-05.bin','wb') as fp:
        ids.tofile(fp);wt.tofile(fp);((X+noise)*r).tofile(fp)
    print(f,'amplitude',amp,'E_no_noise',energy(law,X),'E4',quartic(law,dirs[name]))
if __name__=='__main__':
    for name in ['sel','pair','uni']:
        for law in 'nbs':
            X=prepare(law,name)
            a=brentq(lambda a:energy(law,X*a)-14,.000001,.2)
            write(law,name,a,law+name)
        write('b',name,a,'equal'+name)
