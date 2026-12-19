from pathlib import Path
s=Path('test.py').read_text().split(' def deriv')[0]
exec(s+'''
 q-=q.mean(2,keepdims=True)
 for alpha in [.25,1,-1]:
    v=alpha*q
    for loop in (True,False):
        def op(f):
            m=M(f)
            if not loop:
                for i in range(5):
                    t=f[i::5]
                    m[i::5]+=(np.roll(t,i,2)+np.roll(t,-i,2)-2*t)/8
            return m
        F=v+.5*v*v
        acc=-((1+v)*op(F)+G(v))
        total=lambda a:a.sum()/5
        quadratic=-total(v*op(v))
        cubic=-.5*total(v*op(v*v))
        val=total(acc)
        assert abs(val-quadratic-cubic)<1e-11
        assert abs(total(op(F)))<1e-11 and abs(total(G(v)))<1e-11
        print(seed,alpha,loop,val,quadratic,cubic,abs(acc.mean(2)).max())
''')
for seed in (0,1):run(32,1,seed=seed)
