from extra import extras
from score import *
for lane in [1,2]:
 for job in [*jobs(lane),*extras(lane)]:
    if job[3]!='rest' or not Path(name(job)).exists():continue
    z,W=read(job)
    center=W[:,np.argmin(abs(z)),0]
    t=np.arange(len(center))
    phi=np.unwrap(np.angle(center))
    train=(t>=150)&(t<450)
    fit=np.polyfit(t[train],phi[train],1)
    err=phi-np.polyval(fit,t)
    print(name(job),'slope',fit[0],'amp',min(abs(center/center[0])),'maxstep',max(abs(np.diff(phi))),'maxerr',max(abs(err[450:])))
