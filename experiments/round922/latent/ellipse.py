from probe import *
def ellipse(z,h=6,d=2):
    w=np.unwrap(np.angle(z))
    H=np.column_stack((np.ones(len(z)),np.cos(2*w),np.sin(2*w)))
    T=(w[None,:]-w[:,None])/h
    wt=np.exp(-.5*T*T)
    c=[]
    for p in range(d*2+1):
        A=(wt*T**p)
        c.append(np.c_[(A@(H*abs(z[:,None])**-2)),(A@(H[:,:,None]*H[:,None,:]).reshape(-1,9))])
    M=np.concatenate([np.concatenate([c[i+j][:,3:].reshape(-1,3,3)for j in range(d+1)],2)for i in range(d+1)],1)
    h=np.concatenate([c[j][:,:3]for j in range(d+1)],1)
    theta=np.linalg.solve(M,h[:,:,None])[:,0:3,0]
    a,b,c=theta.T
    e=(b+1j*c)/(a+np.sqrt(a*a-b*b-c*c))
    u=np.unwrap(np.angle(z+e*z.conj()))
    return u-u[0]
def check():
    for k in 'lm':
        z=zeta(samples('isolated',k)[:721,0])
        for h in [2,3,4,6,8]:
            for d in [0,1,2]:
                y=ellipse(z,h,d)
                v=np.diff(y)[250:620]
                print(k,h,d,v.std(),np.diff(v,2).std(),v.mean())
if __name__=='__main__':check()
