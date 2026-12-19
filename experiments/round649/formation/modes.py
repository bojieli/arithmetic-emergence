from score import *
def sectors(a):
    x,p=a[:,0].astype(float),a[:,1].astype(float)
    mean=x.mean(1)
    z=np.fft.fft(x.reshape(len(x),25,5,-1),axis=2)/5
    v=np.fft.fft(p.reshape(len(x),25,5,-1),axis=2)/5
    return mean,z[:,:,2]+1j*v[:,:,2]/.407,z[:,:,4]+1j*v[:,:,4]/.814
def compare(a,h):
    m,u,v=sectors(a)
    M,U,V=sectors(init[None,:,:,h:101:h])
    phase=np.exp(-1j*np.angle(np.sum(U.conj()*u,axis=(1,2))))
    def proj(x,y):
        den=(abs(y)**2).sum()
        c=np.sum(y.conj()*x,axis=(1,2))/den
        return c.real,c.imag,np.sqrt(norm(x-y)/den)
    return np.array([*proj(m[:,None,:],M[:,None,:]),*proj(u*phase[:,None,None],U),*proj(v*phase[:,None,None]**2,V)]).T
if __name__=='__main__':
    for f in sorted(Path('data').glob('*.npz')):
        d=np.load(f)
        if 'modes' in d:z=d['modes']
        elif 'a' in d:z=compare(d['a'],int(d['h']))
        else:continue
        for stop in range(40000,200001,10000):
            if len(z)<=stop//200:break
            q=z[(stop-10000)//200:stop//200+1]
            print(f.stem,stop,*['%.6g'%a for a in q.mean(0)],'std',*['%.6g'%a for a in q.std(0)])
