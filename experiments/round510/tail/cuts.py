from rate import *
for h in [2,1]:
 for kind in ('pair','cut40','cut70','rad','cut125','far'):
    js=[('ab',220,j,kind,h,.1,1100) for j in (0,1,2,-2,-1)]
    if not all(Path(name(job)).exists() for job in js):continue
    a=[];r=[]
    for job in js:
        z,W=read(job);a.append(W[:,np.argmin(abs(z+110)),0])
        row=next(row for row in rates(job,40) if row[8]==0 and row[9]==900)
        r.append(row[20]*1e6)
    r=np.array(r)
    spec=np.fft.fft(np.array(a)/np.mean(a,axis=0),axis=0)*2e5
    first=np.abs(spec[1])
    print(h,kind,'late mean SD m1 m2; m1 arrival .1 1 10 100 ppm; max before150',*np.round([r.mean(),r.std(),*(abs(np.fft.rfft(r))[1:]*.4),*[next(iter(np.where(first>e)[0]),-1) for e in (.1,1,10,100)],max(first[:150])],5),flush=True)
