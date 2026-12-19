import numpy as np
a=np.load('../../round969/walk/walk.npz')
b=np.load('walk.npz')
for k in ['T','ids']:np.testing.assert_array_equal(a[k],b[k])
for tag,u,w in [('original',32500,224500),('offset',65000,65000)]:
    s=a['v'] if tag=='original' else np.load('../../round990/offset/walk.npz')['v']
    coarse=s[u-28054:u+33055]
    fine=b['v'][w-56104:w+66105]
    assert len(fine)==122209 and len(coarse)==61109
    np.testing.assert_array_equal(coarse,fine[28050:28050+61109])
    print(tag,'verified all coarse bonds',len(coarse),w,'fine center',fine[56104])
