from score import *
def reference(h):
    d=np.load('../../round494/moving/weak.npz')
    x,y=np.indices((5,5));opp=(-x%5*5+-y%5).ravel();v=np.arange(25)
    l=np.searchsorted(v[v<=opp],np.minimum(v,opp))
    a=d['A'][50*h:5001:50*h]
    r=np.arange(h,101,h)[None,:]
    return [r*(a[:,2*j-1,l].T+1j*a[:,2*j,l].T) for j in range(1,5)]
def corrected(a,h):
    A,B,C,D=reference(h)
    z=np.fft.fft(a[:,0].astype(float).reshape(len(a),25,5,-1),axis=2)/5
    v=np.fft.fft(a[:,1].astype(float).reshape(len(a),25,5,-1),axis=2)/5
    rot=np.exp(1j*np.angle(((z[:,:,2]+1j*v[:,:,2]/.407)*A.conj()).sum((1,2))))[:,None,None]
    one=(4*z[:,:,2]+1j*v[:,:,2]/.407)/5/rot
    two=(3*z[:,:,4]+1j*v[:,:,4]/.407)/5/(rot**2)
    def comp(x,y):
        c=(x*y.conj()).sum((1,2))/norm(y)
        return c.real,c.imag,np.sqrt(norm(x-y)/norm(y))
    return np.array([*comp(one,A),*comp(two,B)]).T
if __name__=='__main__':
    for f in sorted(Path('data').glob('*.npz')):
        d=np.load(f)
        if 'corr' in d: v=d['corr']
        elif 'a' in d:v=corrected(d['a'],int(d['h']))
        else:
            for t,v in enumerate(corrected(d['examples'],int(d['h']))):
                print(f.stem,'snapshot',t*10000,*['%.7g'%a for a in v])
            continue
        for stop in range(40000,200001,10000):
            if len(v)<=stop//200:break
            q=v[(stop-10000)//200:stop//200+1]
            print(f.stem,'mean',stop,*['%.7g'%a for a in q.mean(0)],'std',*['%.7g'%a for a in q.std(0)])
