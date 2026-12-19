"""Read-only CPU audit for both R393 species, using data copied to cloudml."""
import numpy as np
from pathlib import Path
import sys,json
for idx in [1,2]:
 s=Path(f's{idx}')
 ref=Path(sys.argv[idx])
 assert (s/f'sym{idx}.cu').read_bytes()==(ref/f'sym{idx}.cu').read_bytes()
 assert (s/f'profile{idx}.bin').read_bytes()==(ref/f'profile{idx}.bin').read_bytes()
 print('species',idx)
 for p in sorted(s.glob('h*.json')):
    x=json.loads(p.read_text())
    n=x['args'][0]
    h=x['h']
    assert n*h==540 and n%10==0
    assert x['args'][5]==1
    v=31 if x['args'][12] else 0
    q,=ref.glob(f'n540_s{idx}_a12_dt250_v{v}_*.json')
    a=json.loads(q.read_text())['args']
    a[0]=n
    a[2]=x['args'][2]
    assert a==x['args']
    z=np.loadtxt(p.with_suffix('.dat'))
    if n==540 and a[2]==.25:assert np.array_equal(z,np.loadtxt(q.with_suffix('.dat')))
    assert np.array_equal(z[:,0],np.arange(421))
    # Independent slope by covariance.
    def slope(vec):
        t=z[210:,0]
        t=t-t.mean()
        return t@vec[210:]/(t@t)
    ratio=z[:,63]/z[:,11]
    assert max(abs(ratio))+40<229
    print(n,v,a[2],'E0',z[0,11]*h**3,'loss fraction',z[-1,12]/z[0,11],'E speed',slope(ratio),'charge speed',slope(z[:,64]/z[:,33]),'min aperture margin',229-40-max(abs(ratio)))
