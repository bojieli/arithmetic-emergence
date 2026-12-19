import sys
from model import *
def micro(idx):
    n=4000
    w=np.roll(vc.reshape(5,5,5),(1,1),axis=(1,2)).ravel()
    X=(np.arange(n)-n//2)/50
    q,a,b,z=cases[idx]
    p=X[None,:]-np.array([-a,b])[:,None]
    f=np.cos(z*p)*np.cos(np.minimum(abs(p)/5,1)*np.pi/2)**2*(abs(p)<5)
    f*=np.sqrt(100*.014/np.sum(f*f,axis=1))[:,None]
    packet=sign@f
    k=np.roll(media[7],int(q),axis=0).T
    data=np.array([n,100,4],'i').tobytes()+C.tobytes()+w.tobytes()+k.tobytes()+packet.tobytes()
    raw=subprocess.run(['./micro'],input=data,stdout=subprocess.PIPE,check=True)
    np.save(f'micro{idx}.npy',np.frombuffer(raw.stdout,'d').reshape(4,57))
if __name__=='__main__':
    if len(sys.argv)>1:micro(int(sys.argv[1]))
    else:
        y=np.load('winner.npy')
        a=np.stack([np.load(f'micro{idx}.npy')for idx in refine])
        f=fit(y)
        print('microscopic vs surrogate parity',relative(parity(a),parity(y[refine])),'rms waveform',np.mean((a-y[refine])**2)**.5)
        print('scores microscopic',test(a,f).mean(1),'surrogate',test(y[refine],f).mean(1),'max delta',max(abs((test(a,f)-test(y[refine],f)).mean(1))))
