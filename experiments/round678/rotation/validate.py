from expanded import *
from paired import verify
check()
verify(Path('.'))
data=list(csv.DictReader(open('predictions.csv')))
noise=1e-5*np.random.default_rng(649).normal(size=(2,125,1))*np.array([1.,.4])[:,None,None]*np.exp(-np.arange(801)**2/288)*np.arange(801)
for r in data:
    name=r['case']
    c=np.array([complex(float(r['re'+str(j)]),float(r['im'+str(j)])) for j in range(5)])
    with open(name+'_1e-05.bin','rb') as f:
        assert (idx.ravel()==np.fromfile(f,'i',625)).all()
        assert (w==np.fromfile(f,'d',5)).all()
        fields=np.fromfile(f,'d').reshape(2,125,801)
    assert np.isfinite(fields).all()
    dev=fields-noise
    a=dev[0,:,1]+1j*dev[1,:,1]/m
    p=A.conj()@a
    assert np.max(abs(p/np.linalg.norm(p)-c))<1.e-12
    assert np.max(abs(make(c)-fields))<1.e-12
    z=calculate(c)
    o=max(z[1],max(abs(qorbit().conj()@U@c)**2)/12.5**2)
    if name.startswith('orbit'):z[1]=o
    assert np.max(abs(np.array(z)-[float(r[q]) for q in ['quartic','overlap','gradient','drive','bare','second']]))<1e-9
    print(name,'OK overlap50',o)
