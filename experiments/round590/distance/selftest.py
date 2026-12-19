from bias import *
x=np.load('../../round579/compact/blind.npz')['raw']
assert x.ndim==4 and x.shape[:3]==(681,2,2)
c=Range()
anchors=folders.copy();anchors[270]='../../round583/continuous'
w=Range(anchors)
for i in range(x.shape[-1]):
    t=x[...,i]
    result=c.fit(t)
    print('primary',i,*result)
    print('debias',i,*correct(c,t,debias(result[0])))
    print('four',i,*w.fit(t))
    print('quadratic',i,*c.fit(t,'quadratic'))
    print('linear',i,*c.fit(t,'linear'))
