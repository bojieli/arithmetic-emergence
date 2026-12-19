from score import *
from pathlib import Path
def cum(a):
    return np.vstack([np.zeros(a.shape[1]),np.cumsum(.5*(a[:-1]+a[1:]),axis=0)])
def ledger(law,h,D,dr=2):
    mixed,m,w=[read(law,tag+str(D),h,36,dr) for tag in ('mw','m','w')]
    src=np.stack((w[:,0],m[:,1]),axis=1)
    single=np.stack((m[:,0],w[:,1]),axis=1)
    H=-src[:,:,7]
    G=single[:,:,7]-mixed[:,:,7]
    y=mixed[:,:,3]-single[:,:,3]
    y=(y-y[0])*[1,-1]
    I=c*c/D*cum(cum(H))
    K=c*cum(H)
    grad=c*c*cum(cum(src[:,:,9]))*[-1,1]
    sid=law+' '+h+' '+str(D)
    print(sid,'final measured displacement',y[-1])
    print('quiet-force component, front component, fraction front',I[-1],K[-1],K[-1]/(I[-1]+K[-1]))
    print('final measured minus predicted, fraction',(y-I-K)[-1],(y/(K+I+1e-30)-1)[-1])
    if float(h)<=2:print('final gradient',grad[-1])
    print('retarded point activation',D/c)
    for start,stop in [(260,300),(300,340),(340,390),(390,440)]:
        sl=slice(start,stop+1)
        def fit(a):return np.polyfit(t[sl],a,1)[0]
        meas=fit(mixed[sl,:,6])/fit(single[sl,:,6])-1
        pred=-fit(cum(H)[sl])
        print('window',start,stop,'pair field',G[sl].mean(0),'observed phase',meas,'probe estimate',pred,'residual ppm',(meas-pred)*1e6)
    print('t>=D/c normalized displacement RMS error')
    inds=t>=D/c
    for z in ([I,K+I,grad] if float(h)<=2 else [I,K+I]):
        print(np.sqrt(np.mean((y[inds]-z[inds])**2,0))/y[-1])
    for i in range(2):
        np.savetxt(f'{law}_{h}_{D}_{i}_ledger.csv',np.column_stack([t,H[:,i],G[:,i],y[:,i],I[:,i],K[:,i],grad[:,i],mixed[:,i,6]-single[:,i,6]]),delimiter=',',header='t,Hprobe,Hpair,observed_inward,static_part,front_part,grad_prediction,phase_difference')
if __name__=='__main__':
    for law,h in [('tour','.04'),('uniform','.04'),('tour','.08')]:
        for D in (200,240):
            try:ledger(law,h,D)
            except FileNotFoundError:pass
