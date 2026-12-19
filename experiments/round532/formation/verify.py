from score import *
from fixed import adjust
for name,n,bins in [('data',12,10),('train',8,17),('test',20,17),('half',4,17)]:
    files=sorted(Path(name).glob('*.npz'))
    assert len(files)==n
    for f in files:
        y=np.load(f)['y']
        assert np.isfinite(y).all() and np.all(y[:,0]==np.arange(0,18001,2)) and y.shape==(9001,bins)
        assert (y[:,5]<y[:,6]).all() and (y[:,6]<18.3).all()
        if bins==17:
            assert np.max(abs(y[0,14:]))<1.e-14
    print(name,len(files),'valid histories')
scores=list(csv.DictReader(open('scores2.csv')))
assert len(scores)==20*2*3*14
for r in scores:
    if r['model']!='central':continue
    y=np.load(Path('test')/(r['name']+'.npz'))['y']
    b=int(r['b'])
    s=y[y[:,0]<b][-1000:,14]
    assert abs(adjust('central',s.mean())-float(r['pred']))<1.e-12
    assert abs(adjust('central',s[::-1].mean())-float(r['pred']))<1.e-12
    assert int(r['passed'])==int(int(r['gate']) and float(r['peak'])<1 and float(r['frac'])<.001)
print('central predictions verified under snapshot reversal')
