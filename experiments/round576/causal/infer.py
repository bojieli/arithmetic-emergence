import numpy as np
names=['unit','matched','split']
truth=np.vstack([np.ones((2,3)),np.sqrt(.75+.25*np.cos(2*np.pi*np.arange(3)/5))])
def extract(file,lo=10,hi=65):
    z=np.fromfile(file+'.bin').reshape(3,3,6,2601)
    t=np.arange(2601)*.025
    pick=(t>=lo)&(t<=hi)
    # 6th order derivative
    d=sum(c*(np.roll(z,-i,axis=-1)-np.roll(z,i,axis=-1)) for i,c in enumerate([0,45,-9,1]) if i)/(60*.025)
    d[...,-3:]=np.gradient(z,.025,axis=-1,edge_order=2)[...,-3:]
    energy=(z[...,pick]**2).sum(-1)
    delay=(z[...,pick]**2*t[pick]).sum(-1)/energy
    freq=np.sqrt((d[...,pick]**2).sum(-1)/energy)
    edge=(z[...,(t>=hi-2)|(t<=lo+2)]**2).sum(-1)/energy
    return delay,freq,edge
def generate(delay,freq,count,noise,seed):
    rng=np.random.default_rng(seed)
    shape=(count,1,1,1)
    def clock():
        return rng.choice([-1,1],size=shape)*rng.uniform(.4,2.2,shape),rng.uniform(-200,200,shape)
    a,o=clock()
    b,p=clock()
    # Repeat in same stationary medium. Times in simulation units never sent.
    emit_A=np.arange(54).reshape(1,3,3,6)*200+500.
    emit_B=emit_A+100
    jitter=lambda:rng.normal(0,.01*noise,(count,3,3,6))
    Fa=freq/abs(a)*(1+rng.normal(0,.001*noise,(count,3,3,6)))
    Fb=freq/abs(b)*(1+rng.normal(0,.001*noise,(count,3,3,6)))
    first,again=100.,11600.
    two=np.array([first,again])[None,:]
    repeat_a=a[:,0,0]*two+o[:,0,0]
    repeat_b=b[:,0,0]*(two+delay[0,0,0]+rng.normal(0,.01*noise,(count,2)))+p[:,0,0]
    msg=(repeat_a,repeat_b,a*emit_A+o,b*(emit_A+delay+jitter())+p,b*emit_B+p,a*(emit_B+delay+jitter())+o,Fa,Fb)
    return msg,a,b
def recover(msg):
    a,b,ta,ub,tb,ua,fa,fb=msg
    signed=(np.diff(a)/np.diff(b)).reshape(-1,1,1,1)
    lag=abs((ua-ta)+(ub-tb)*signed)/2
    freq=(fa+fb/abs(signed))/2
    x=freq**-2
    y=lag**-2
    av=lambda q:q.mean(-1,keepdims=True)
    slope=av((x-av(x))*(y-av(y)))/av((x-av(x))**2)
    intercept=av(y)-slope*av(x)
    ratio=np.sqrt(intercept[:,:,1:,0]/intercept[:,:,:1,0])
    return ratio,lag,freq,signed
if __name__=='__main__':
    answers={}
    for file in ['coarse','mid','half','wide','large','fine']:
        lag,w,edge=extract(file)
        msg,a,b=generate(lag,w,256,0,576)
        estimate,estimated,fw,signed=recover(msg)
        print(file,'gauge',abs(estimated/abs(a)-lag).max(),abs(fw*abs(a)-w).max(),'invariance',np.ptp(estimate,axis=0).max(),'edge',edge.max())
        print(file,'ratios',estimate[0].ravel(),'raw lowest', (lag[:,:1,0]/lag[:,1:,0]).ravel())
        answers[file]=estimate[0]
        lag2,w2,_=extract(file,12,63)
        e2=recover(generate(lag2,w2,1,0,576)[0])[0]
        print('gate sensitivity',abs(e2-estimate[0]).max())
    rich=(4*answers['fine']-answers['mid'])/3
    print('truth',truth[:,1:].ravel(),'extrapolated',rich.ravel())
    lag,w,_=extract('fine')
    msg,a,b=generate(lag,w,256,1,575)
    est,d,f,s=recover(msg)
    print('relative rate errors',np.percentile(abs(s*b/a-1),[50,95,100]))
    print('orientation',np.sum(s*b/a>0))
    print('ratio absolute errors',np.percentile(abs(est-truth[:,1:]),[50,95,100],axis=0))
    print('high precision',np.sum(np.all(abs(est[:,:2]-1)<.02,axis=2),axis=0),'split',np.sum(np.all(abs(est[:,2]-1)>.05,axis=1)))
    err=abs((msg[3]-msg[2])/abs(a)-lag)
    print('naive one-way median',np.median(err))
    for bias in [.5,2.,4.]:
        d=lag.copy();d[:,1:]+=bias
        print('delay',bias,'ratios',recover(generate(d,w,1,0,576)[0])[0].ravel())
    np.savez_compressed('messages.npz',**{f'col{i}':v[:4] for i,v in enumerate(msg)})
