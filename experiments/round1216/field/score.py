import numpy as np,csv
from pathlib import Path
from scipy.interpolate import PchipInterpolator
rows=[]
for h in (.25,.125):
    for kind in (1,2):
        if not Path(f'{h}_{kind}.dat').exists():continue
        a,b=[np.loadtxt(f'{h}_{j}.dat') for j in (0,kind)]
        assert a.shape==b.shape==(1473,33)
        t=b[:,0]
        for m,method in enumerate(['force','weak','phases','lag','fixed']):
            o=3+5*m
            x=b[:,o]
            vmax=np.max(abs(np.diff(x)))*4/np.sqrt(.95)
            assert vmax<1
            tau=np.r_[0,np.sqrt(.25**2-np.diff(x)**2/.95).cumsum()]
            # Rest calibration uses lab time (rest path should be numerically still).
            assert max(abs(a[:,o]))<1e-8
            ph=[];amp=[];inc=[]
            for i in (1,3):
                p=[]
                for q in (a,b):
                    z=q[:,o+i]-1j*q[:,o+i+1]
                    p.append(np.unwrap(np.angle(z/z[0])))
                    amp.append(abs(z/z[0]));inc.append(np.diff(p[-1]))
                ph.append(PchipInterpolator(p[0],t,extrapolate=False)(p[1]))
            for end in (208,360):
                stop=4*end
                w=np.arange(512,stop+1)
                speed=np.polyfit(t[w],x[w],1)[0]/np.sqrt(.95)
                i,j=np.triu_indices(len(w),1)
                i=w[i];j=w[j]
                mask=tau[j]-tau[i]>=32
                i=i[mask];j=j[mask]
                err=np.array([(q[j]-q[i])/(tau[j]-tau[i])-1 for q in ph])*1e6
                err=np.vstack([err,err[1]-err[0]])
                peaks=np.abs(err).max(axis=1)
                bad=np.count_nonzero((np.abs(err)>500).any(axis=0)|~np.isfinite(err).all(axis=0))
                ret=np.min(b[w,28+m])
                amin=np.min(np.array(amp)[:,:stop+1])
                turns=np.array(inc)[:,:stop]
                passed=speed>.14 and ret>.5 and amin>.05 and turns.min()>0 and turns.max()<np.pi and bad==0
                result=dict(h=h,drive=kind,method=method,end=end,speed=speed,maxspeed=vmax,x128=x[512],xend=x[stop],first=peaks[0],second=peaks[1],pair=peaks[2],bad=bad,n=len(i),ret=ret,amp=amin,minstep=turns.min(),maxstep=turns.max(),passed=int(passed))
                print(h,kind,method,end,*[round(result[n],5) for n in ['speed','x128','xend','first','second','pair','bad','n','ret','amp','passed']])
                rows.append(result)
if len(rows)==40:
    with open('scores.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
