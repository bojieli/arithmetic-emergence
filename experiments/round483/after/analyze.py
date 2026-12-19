import numpy as np, csv
def vector(W):
 mag=np.linalg.norm(W,axis=1)
 z=(W[1:]*W[:-1].conj()).sum(axis=1)
 return mag,np.r_[0,np.cumsum(np.angle(z))],np.r_[1.,abs(z)/(mag[1:]*mag[:-1])]
def scalar(z):
 return vector(z[:,None])
def table(run):
 d=np.fromfile(run+'.bin')
 d=d[:len(d)//103*103].reshape(-1,103)
 t,core,whole=d[:,:3].T
 assert np.array_equal(t,np.arange(len(t))*2)
 W=d[:,3::2]+1j*d[:,4::2]
 R=W[:,25:]; W=W[:,:25]
 threshold=t[np.argmax(core>1)] if max(core)>1 else np.nan
 print(run,'end',t[-1],'first',threshold,'peak',max(core),'at',t[np.argmax(core)])
 z={'y0':scalar(W[:,0]),'y2':scalar(W[:,2]),'mean':scalar(W[:,:5].mean(axis=1)),'adaptive':vector(W),'radial':vector(R),'radial_mean':scalar(R[:,:5].mean(axis=1))}
 for i in (1,3,4):z['y%d'%i]=scalar(W[:,i])
 for label,(amp,phi,ov) in z.items():
    for shift in (0, int(threshold-13724) if np.isfinite(threshold) and threshold!=13724 else None):
        if shift is None:continue
        for a,b,u,v in [(3000,9000,9000,12000),(3000,9000,12000,20000),(3000,9000,20000,35000),(20000,25000,25000,35000)]:
            x=t-shift
            if x[-1]<u+500:continue
            train=(x>=a)&(x<b)
            test=(x>=u)&(x<=v)
            fit=np.polyfit(x[train],phi[train],1)
            err=phi[test]-np.polyval(fit,x[test])
            slope=np.polyfit(x[test],phi[test],1)[0]
            mag=min(amp[test])/amp[0]
            jump=max(abs(np.diff(phi[test])))
            conf=min(ov[test])
            w.writerow([run,label,shift,a,b,u,min(v,x[-1]),mag,jump,conf,int(mag>.5 and jump<np.pi/2 and conf>.99),fit[0],slope,slope/fit[0]-1,max(abs(err)),err[-1],np.std(err)])
            if not shift and label in ('y0','y2','mean','adaptive','radial') and u>=12000: print(label,u,*['%.6g'%k for k in (mag,jump,conf,slope/fit[0]-1,max(abs(err)),err[-1])])
if __name__=='__main__':
 with open('scores.csv','w') as file:
    w=csv.writer(file)
    w.writerow('run label shift train_a train_b test_a test_b minamp jump overlap gates fit rate drift maxerr enderr sd'.split())
    for run in ['base','half','dt','zero']:table(run)
