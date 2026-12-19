from loop import *
def match(G,t,lbl,control=False):
    X=field(t['Y'],t['u'])
    L=spec(X)
    s=np.mean(X*X,axis=1)
    q=np.mean(t['u']**2,axis=1)
    vals=det(L)+B/2-radial(X)*(MU**2/(8*B))
    linear=G.w@vals
    E0=t['E']-m*t['J']
    raw=E0+linear-dm*t['J']/(2*m)
    ct1=E0+linear-dm/2*(G.w@(s*q))
    ct2=E0+linear-dm/2*(G.w@((s-q)*q))
    i=np.argmin(L.min(axis=1))
    print(lbl,'E0',E0,'linear',linear,'raw',raw,'ct1',ct1,'ct2',ct2,'min',L[i].min(),'at r',G.r[i])
    if control:
        for h in [1e-4,1e-5,1e-6]:
            a=np.array([1,-1])*h
            z=field(t['Y'][:1],t['u'][:1]*(1+a[:,None]))
            v=loop(z); vr=radial(z)
            print('grad',lbl,h,(v[0]-v[1])/(2*h),(vr[0]-vr[1])/(2*h))
def gap(x):
    return 2*(loop(field(np.ones((1,5)),vec[None,:]*x))-loop(np.ones((1,25))))[0]/x**2
dm=(4*gap(.00125)-gap(.0025))/3
print('dm2',dm)
if __name__=='__main__':
    R,h=map(float,sys.argv[1:]);G=b.Grid(3,R,h)
    configure(G,MU,'cw')
    p=np.load(f'cw-1.0-{R}-{h}.npz')
    T={k:p[k].item() if p[k].ndim==0 else p[k] for k in p.files}
    control=R==200 and h==.25
    if control:verify()
    for tg in [T['w'],.37,.33,.30]:
        while abs(tg-T['w'])>1e-10:
            T=b.newton(G,T['Y'],T['u'],w=T['w']+np.clip(tg-T['w'],-.003,.003))
        match(G,T,'edge' if tg>.38 else str(tg),control)
