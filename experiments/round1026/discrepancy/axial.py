from calc import *
def generate(tag,dr,dz,dt):
    index=data('tour')[0]
    _,U=profile(tag)
    U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
    x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
    cl=(np.searchsorted(i[i<=opp],np.minimum(i,opp))[:,None]*5+np.arange(5)).ravel()
    rep=np.unique(cl,return_index=True)[1]
    idx=cl[index[rep]]
    rho=np.arange(0,210,dr);z=np.arange(0,210,dz)
    r=np.hypot(rho[:,None],z)
    u=np.minimum(r/(c*.02),19998)
    lo=u.astype(int)
    f=U[:,rep]
    p=np.clip((96-r)/16,0,1)
    f=(f[:,:,lo]*(1-(u-lo))+f[:,:,lo+1]*(u-lo))*(p**3*(10+p*(-15+6*p)))
    v=np.clip((z/c-155)/70,0,1)
    inc=-.0031655*.3*np.array([v**3*(10+v*(-15+6*v)),30/70*v**2*(1-v)**2])
    shell=len(sys.argv)>5
    if shell:
        x=r/c-155
        t=np.clip(x/70,0,1)
        b=t**3*(10+t*(-15+6*t))
        a=70*t**4*(2.5+t*(-3+t))+np.maximum(x-70,0)
        inc=-.0031655*.3*np.array([a,b])/np.maximum(1,r/c)
    else:
        inc=inc[:,None,:]
    def run(s):
        print(tag,dr,dz,dt,s,flush=True)
        raw=subprocess.check_output(['./ax',str(len(rho)),str(len(z)),str(dr),str(dz),str(dt)],input=idx.astype('i').tobytes()+(f+s*inc[:,None,:,:]).tobytes())
        return np.frombuffer(raw,'d').reshape(-1,65)[:,cl]
    a=np.load(f'{tag}_{dr}_{dz}_{dt}.npz')['a'] if shell else run(0)
    p=(run(1)+run(-1))*.5-a
    if shell:
        np.savez(f'{tag}_sphere_{dr}_{dz}_{dt}.npz',p=p)
    else:np.savez(f'{tag}_{dr}_{dz}_{dt}.npz',a=a,p=p)
if __name__=='__main__':generate(sys.argv[1],*map(float,sys.argv[2:5]))
