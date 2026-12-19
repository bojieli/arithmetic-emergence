from band import *
def study(k):
    v,q,r=raw(k)
    dt=np.sqrt(1-v*v)
    phi=-np.unwrap(np.angle(q))
    age=np.arange(len(q))*dt
    a=bp(np.log(abs(q)),dt)
    b=bp(np.diff(phi)/m/dt,dt)
    u=np.conj(q)/abs(q)
    # Approximate backward amplitude demodulating at exactly twice the locally evolving angle
    w=butter(4,.18,fs=2*np.pi/dt,output='sos')
    beta=2*sosfiltfilt(w,a*u.conj()**2)
    W=np.diff(phi)/dt
    pred=-2*(W/m)*np.sinc(W*dt/np.pi)*CubicSpline(age,a)(age[:-1]+dt/2)
    s=slice(2100,7900)
    print(k,'ppm band phase, predicted, rms missed, median backward ppm, relative magnitude quartiles',*np.round(np.r_[np.std(b[s]),np.std(pred[s]),np.std(b[s]-pred[s]),np.median(abs(beta[s])),np.percentile(abs(beta[s]),[10,90])]*1e6,6))
for k in ['rest','timer','finer','wider','symr','tr','freer','freem','moving','finem','timem']+train+test:study(k)
