from prior import *
m=Model()
x=np.load('../compact/blind.npz')['raw']
for dev in [0,1e-4,1e-3,.01]:
    z=x*(1+dev*np.array([-.7,0,1,.4])[None,:,None])
    for i in range(5):
        data=z[...,i]
        t,D,g,margin=profile(m,data,subsets['single'])
        ref=np.einsum('i,itk->tk',m.weights(D),m.T[:,t:t+len(data),:,0])
        # Channel-specific residual fit after profiling start and distance from the positive pole
        coeff=[]
        for j in [0,2,3]:
            ctx=m.context(data,I[[j]],t)
            y,B,_=ctx
            h=np.linalg.lstsq(np.einsum('i,ijk->jk',m.weights(D),B),y,rcond=1e-9)[0]
            coeff.append(h[0])
        data=data.copy()
        data[:,[0,2,3]]*=g/np.array(coeff)
        for j in [1,4]:
            v=m.inputs(m.context(data,P[:2],t,j),D,g,1)
            print(f'mismatch{dev}diff{j}',i,D,*v,400+t,g,margin)
