from score1002 import *
def age(q,hold,delay):
    a=states(q,hold,.0625)['0.0']
    p=np.load(f'shift_{hold}_{q}_{delay}.npy')
    unit=np.exp(4j*np.pi*np.arange(5)/5)/5
    k=p.reshape(len(a),25,5)@unit
    Z=a.reshape(len(a),25,5)@unit
    dphi=np.imag(k@Z[0].conj()/(Z@Z[0].conj()))
    u=phase(a,'project')
    return CubicSpline(u,T)(u,1)*dphi*3165.5
out=[]
for q in 'mp':
    for hold in ['stripped','loaded']:
        y=np.stack([age(q,hold,d)[707+d:1073+d]for d in [0,551,1104]])
        c=y.mean(0)
        err=y-c
        rms=lambda z:np.mean(z*z)**.5
        print(q,hold,'raw post pulse RMS, cross-launch RMS, fraction, worst individual departure, correlation with mean',np.round([rms(y),rms(err),rms(err)/rms(y),abs(err).max(),*[np.corrcoef(z,c)[0,1]for z in y]],6))
        out.append(y)
np.save('post.npy',np.array(out))
