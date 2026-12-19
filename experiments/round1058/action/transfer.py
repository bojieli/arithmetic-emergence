from edges import *
np.set_printoptions(linewidth=220,suppress=True)
def drift(q,n0,n1,width=45):
    a=[];b=[]
    for law in ['plus','minus']:
        x0=state(n0,q,law)[0]
        x1=state(n1,q,law)[0]
        x=savgol_filter(x0,width,4)
        v=savgol_filter(x0,width,4,deriv=1)
        delta=savgol_filter(x1-x0,width,4)
        m=wave(n1,law)-wave(n0,law)
        db=interp(m[:,:11],x*c)
        a.append(integ(db,initial=0)[880:].mean()*1e6)
        b.append((v*delta)[880:].mean()*1e6)
    y=estimate(n1,q,width)[0]-estimate(n0,q,width)[0]
    a,b=pair(np.array(a)),pair(np.array(b));d=a-b
    for i in [0,1]:
        print(q,n1,n0,width,'odd' if i==0 else 'even','fixed,endpoint,pred,Y_H,Y_P, H failure, P failure, effective q',np.round([a[i],b[i],d[i],*y[i,2:4],*(y[i,2:4]-d[i]),*((y[i,2:4]+b[i])/a[i] if abs(a[i])>100 else [np.nan,np.nan])],5))
for q,n0,n1 in [('l',998,1006),('p',998,1006),('p',1006,1018),('l',1006,1018),('m',998,1056),('p',1006,1041)]:
    try:
        for w in [45,21,65]:drift(q,n0,n1,w)
    except FileNotFoundError: print(n1,q,'pending')
