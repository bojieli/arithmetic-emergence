from generate import *
rng=np.random.default_rng(1181)
h=.25;L=256
eig,U=np.linalg.eigh(M)
f=np.sin(np.sqrt(abs(eig)))/np.sqrt(abs(eig)+1e-30)
b=(1-np.cos(np.sqrt(abs(eig))))/(abs(eig)+1e-30)
f[0]=b[0]=0
F=(U*f)@U.T;R=(U*b)@U.T
L1=U[:,1:11]@U[:,1:11].T
Y=rng.uniform(-.06,.06,(L,125))
Y-=Y.mean(axis=1,keepdims=True)
Z=Y@L1;Z*=.06/abs(Z).max()
D=lambda x:(np.roll(x,-1,0)-x)/h
with open('input.bin','rb') as g:
 idx=np.fromfile(g,'i',500)
 for mode in ['X','Z']:
    orbit=np.fromfile(g,'i',625).reshape(125,5)
    coeff=sum(.4*k*np.sin(np.arange(5)*2*np.pi*k/5)for k in (1,2))
    raw=np.fromfile(g,'d',500).reshape(2,2,125)
    for both in (0,1):
        u,v=raw[0]+both*raw[1]
        for width in [.5,4]:
            y=np.exp(-.5*((np.arange(L)-L/2)*h/width)**2)[:,None]
            s=D(y*u);sd=D(y*v)
            rot=y*(u[orbit]@coeff)
            J=-.5*(rot*y*v).sum()
            A=s*D(rot)*.5/J
            mic=lambda z:np.sum(A*(z@F))
            prep=np.sum(A*((s*sd)@R))
            print(mode,both,width,'generic light matched',mic(Y),mic(Z),prep)
            if mode=='X'or not both:assert abs(mic(Z))<1e-13
