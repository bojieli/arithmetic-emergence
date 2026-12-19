from model import *
for j in [55,67]:
    x=np.load(f'{j}_native.npy')
    f=old(j)
    assert relative(parity(x),parity(f))<.02
    for ix in [slice(24,88),slice(88,None)]:
        assert abs(test(x[ix],fit(x)).mean()-test(f[ix],fit(f)).mean())<.005
    print(j,'validated')
