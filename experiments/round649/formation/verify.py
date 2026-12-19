from score import *
assert len(list(Path('data').glob('*.npz')))==22
for f in Path('data').glob('*.npz'):
    d=np.load(f)
    t=d['y'][:,0]
    assert len(t) in (20001,60001) and (np.diff(t)==2).all()
    assert np.isfinite(d['y']).all()
    assert (d['q'][:,0]==t[::100]).all()
    assert np.isfinite(d['q']).all()
    a,b,c,e,v=diagnostics(d['examples'],int(d['h']))
    assert np.max(np.abs(d['q'][::50,1:]-np.column_stack((a,b,c,e,v))))<1.e-8
for f in Path('export.txt').read_text().splitlines():
    with open(f,'rb') as h:
        assert (np.fromfile(h,'i',625).reshape(125,5)==idx).all()
        assert (np.fromfile(h,'d',5)==w).all()
        q=np.fromfile(h,'d').reshape(2,125,801)
        assert (q[:,:,0]==0).all()
        if f=='gaussian_1e-05.bin':
            d=np.load('data/space70.npz')
            assert np.max(np.abs(q[:,:,1:101]-d['examples'][0]))<1.e-7
print('verified 22 histories and 12 R629-format binaries')
