from rate import *
for p,h,dt in [('ab',2,.1),('cb',2,.1),('ab',2,.05),('ab',1.5,.1)]:
 for kind in ('pair','rad','carrier','both','far'):
    js=[(p,220,j,kind,h,dt,1100) for j in (0,1,2,-2,-1)]
    if not all(Path(name(job)).exists() for job in js):continue
    a=[];r=[]
    for job in js:
        z,W=read(job);a.append(W[:,np.argmin(abs(z+110)),0])
        row=next(row for row in rates(job,40) if row[8]==0 and row[9]==900)
        r.append(row[20]*1e6)
    r=np.array(r)
    spec=np.fft.fft(np.array(a)/np.mean(a,axis=0),axis=0)*2e5
    print(p,h,dt,kind,'late mean SD m1 m2,early max m1 m2',*np.round([r.mean(),r.std(),*(abs(np.fft.rfft(r))[1:]*.4),*(np.max(abs(spec[1:3,:150]),axis=1))],5),flush=True)
