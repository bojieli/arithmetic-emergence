"""Read headerless R690 output. All 100-radius moments are about the launch origin."""
import sys
import numpy as np


def load(path):
    x=np.loadtxt(path,ndmin=2)
    assert x.shape[1]==24 and np.isfinite(x).all()
    np.testing.assert_array_equal(x[:,0],np.arange(len(x))*50)
    assert np.all(x[:,1:4]>0)
    return x


def derived(x):
    center=x[:,8:11]
    raw=x[:,[[11,14,15],[14,12,16],[15,16,13]]]
    cov=raw-center[:,None,:]*center[:,:,None]
    lam=np.linalg.eigvalsh(cov)
    assert np.all(lam>0)
    tr=lam.sum(1)
    anis=np.sqrt(1.5*((lam/tr[:,None]-1/3)**2).sum(1))
    mixed=x[:,21]-(center*x[:,[16,15,14]]).sum(1)+2*center.prod(1)
    skew=mixed/tr**1.5
    return np.column_stack((x[:,1:4],np.linalg.norm(center,axis=1),
                            np.linalg.norm(x[:,18:21],axis=1),np.sqrt(lam),
                            anis,skew,x[:,17]))


def report(name):
    x=load(name)
    y=derived(x)
    print(name,'t E50 E100 Et |COM100| |COMtotal| rms1 rms2 rms3 shape skewXYZ oddPower')
    for t in sorted({0,1500,x[-1,0]}):
        if t<=x[-1,0]:
            print(int(t),*('%.9g'%q for q in y[x[:,0]==t][0]))
    if 1500<=x[-1,0]:
        print('E50(1500)>10',y[30,0]>10)
    if 40000<=x[-1,0]:
        late=y[(x[:,0]>30000)&(x[:,0]<=40000)]
        print('30-40k',*('%.9g'%q for q in late.mean(0)))
        print('E100>10',late[:,1].mean()>10,'shape<initial',late[:,8].mean()<y[0,8],
              'max COM100',late[:,3].max(),'mean abs skew',np.abs(late[:,9]).mean(),
              'max oddPower',late[:,10].max())


if __name__=='__main__':
    for name in sys.argv[1:]:
        report(name)
