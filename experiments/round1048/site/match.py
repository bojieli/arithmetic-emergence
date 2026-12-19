import numpy as np
x=np.load('../../round969/walk/walk.npz')
y=np.load('walk.npz')
for k in ('T','ids'):np.testing.assert_array_equal(x[k],y[k])
np.testing.assert_array_equal(x['v'][35000-30554:35001+30554],y['v'][227000-30554:227001+30554])
print('all 61109 bonds verified')
