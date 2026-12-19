from late import *
for q in 'lmp':
    z=state(q,mesh)
    a=iso(q,0)
    x=np.array([record('938/triple/'+tag,q,0,1080) for tag in ['pair','inverse']])
    y=(x.mean(0)-a)*1e6
    b=z['y']*(E*E*1e6)
    print(q,'mean absolute neutral observed model',mean(y).mean(),mean(b).mean())
    for name,r in [('null',y),('model',y-b)]:
        print(q,name,'channel RMS',np.mean(r[slice_]**2)**.5,'neutral RMS',np.mean(r[slice_].mean(1)**2)**.5)
    for i in [1,2]:
        c=state(q,f'1.0_0.0625_{i}')['y']*E**2*1e6
        print(q,i,'mean neutral',mean(c).mean())
