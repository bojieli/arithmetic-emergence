from ablate import *
for q in 'lmp':
    src=[r for r in 'lmp'if r!=q]
    opt=('carrier_only','bound','none',1)
    A=np.mean([transform(r,profile_data(r)[1].mean(0),opt) for r in src],0)
    b=fit(A,1e-8)
    c=coefficient(q,b,opt)
    print(q,'scaled',b[0],'effective',c[2])
    for r in [1028,1027,1008]:
        if r==1008 and q=='m':continue
        print(r,[(np.sqrt(rms[0]),late[0])for rms,late in dense(q,r,c[None])])
