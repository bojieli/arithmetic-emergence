from compare import *
for root in [789,790]:
 for f in sorted(Path(f'../../round{root}/volume').glob('*_pair*_.04_760_*.txt')):
    law,job,h,T,dr=f.stem.split('_')
    D=int(job[4:]);dt=.02
    v=np.loadtxt(f).reshape(761,2,3,10)
    if dr=='2':
        R=dict(tour=769,rotor=770,xy=771)[law]
        x=np.loadtxt(f'../../round{R}/distances/tour_{job}_.04_760_2.txt').reshape(761,2,3,8)
        phase=x[:,:,1,6].mean(axis=1)
    else:phase=.407*t
    for lo in [560,600]:
        w=np.polyfit(t[lo:],phase[lo:],1)[0]
        beta=(np.sinc(w*dt/(2*np.pi))*w/.407)**2
        pred=(1-beta*np.exp(-1j*w*dt))/(1+beta)
        u=np.linspace(-1,1,761-lo)
        P=np.polynomial.legendre.legvander(u,3)
        X=np.column_stack([P]+[P*trig(2*w*m*t[lo:,None]) for m in range(1,3)for trig in [np.cos,np.sin]])
        inv=np.linalg.pinv(X)
        def phasor(z):
            b=inv@z[lo:]
            mid=np.array([1,0,-.5,0])
            return (mid@(b[4:8]-1j*b[8:12]))/(mid@b[:4])
        for kind in ['power','moment']:
            arr=[]
            for k in [3,6]:
                y=v[:,:,1,k+1]
                if kind=='moment':y=y*v[:,:,1,k]
                arr.append(phasor(y))
            print(law,dr,D,lo,kind,'pred',np.round(pred,6),'observed',np.round(arr[1]/arr[0],6),'abs position / both',abs(arr[0]/arr[1]))
