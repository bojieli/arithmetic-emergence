from score import *
def axis(law,job):
    nr,nz,idx,d,gen=prepare(law,job,.04,2,2)
    z=(np.arange(nz)-nz//2)*.04
    a=np.empty((2,125,nz))
    for m in range(25):
        a[:,5*m:5*m+5]=next(gen)[:,:,0]
        for i in range(12,nr,12):next(gen)
    return z,a
for law in ('uniform','tour'):
    for D in (200,240):
        z,pair=axis(law,'pair'+str(D))
        z,single=axis(law,'scale'+str(D))
        s=1-c*Q/D
        excess=pair.copy()
        for center in (-D/2,D/2):
            # In the detector the only effect of adding the second body initially is an analytic tail.
            shift=round(center/.04)
            other=-center
            j=np.where(abs(z-center)<47.)[0]
            delta=pair[:,:,j]-single[:,:,j-shift]
            ids,d,chi=data(law)
            tail=-c*Q/np.maximum(1,abs(z-other))
            grad=chi[(np.arange(len(z))-len(z)//2)%len(d)].T*np.gradient(tail)
            residual=delta[0]-(tail[j]+grad[:,j]-(s-1))
            assert abs(residual).max()<5e-15
            assert abs(delta[1]).max()<5e-15
            print(law,D,center,'initial tail error',abs(residual).max(),'tail variation',abs(delta[0]).max(),'corrector',abs(grad[:,j]).max())
        mask=abs(z)<D/2-96-.04
        assert not pair[1,:,mask].any()
        print('gap max velocity',abs(pair[1,:,mask]).max(),'counter displacement RMS in gap',np.sqrt(np.mean(pair[0][:,mask].var(0))))
for D in [200,240]:
    nr,nz,*_=prepare('tour','pair'+str(D),.04,2,320)
    print('D',D,'predicted closure redshift',prediction(D,320),'nr nz',nr,nz,'GPU field bytes',nr*nz*125*16)
for R in [28,36,42]:score('uniform','pair200','2',100,R,25)
score('uniform','raw200','2',100,36,25)
