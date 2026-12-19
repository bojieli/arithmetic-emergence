from score1002 import *
for q in 'mp':
    for hold in ['loaded','stripped']:
        p=np.load(f'shift_{hold}_{q}_0.npy')
        a=states(q,hold,.0625)['0.0']
        unit=np.exp(4j*np.pi*np.arange(5)/5)/5
        k=p.reshape(len(a),25,5)@unit
        Z=a.reshape(len(a),25,5)@unit
        z=np.imag(k@Z[0].conj()/(Z@Z[0].conj()))
        # Central symmetric derivative of rest-projection inverse
        u=phase(a,'project')
        t=CubicSpline(u,T)(u,1)*z*3165.5
        v=t[992:2177]
        y=np.convolve(v,np.ones(81)/81,'valid')
        b=y-y.mean()
        k=np.abs(np.fft.rfft(b,8*len(b))).argmax()
        h=2*np.pi*k*np.arange(len(b))/(8*len(b))
        H=np.stack([np.ones(len(b)),np.sin(h),np.cos(h)],1)
        fit=H@np.linalg.lstsq(H,y,rcond=None)[0]
        print(q,hold,'raw time response first and last averaged age, min/max, SD, crossings, dominant period, variance fraction',np.round([y[0],y[-1],y.min(),y.max(),b.std(),np.sum(y[:-1]*y[1:]<0),8*len(b)/k,1-np.mean((y-fit)**2)/np.mean(b*b)],4),flush=True)
