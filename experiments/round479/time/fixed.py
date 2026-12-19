from longscore import *
for job in jobs():
 D,j,kind,h,dt=job
 if kind not in ('pair','quench') or not Path(path(job)).exists():continue
 x,v,phi,amp,jump=read(job,-30,-1)
 xr=read(job,-30,1)[0]
 rest=read((0,0,'rest',h,dt),-30,-1)[2]
 W,z=load(job)
 w=slope(rest)
 det=CubicSpline(z,W[:,:,0],axis=1)
 fixed=np.unwrap(np.angle(det(-D/2)))
 carriergradient=(det(x,1).diagonal()/det(x).diagonal()).imag/w
 pred=-(1-A/(xr-x))*v/np.sqrt(1-v*v)
 print(*job,'fixed',slope(fixed-rest)/w,'tracked',slope(phi-rest)/w,'difference',slope(fixed-phi)/w,'gradient response',np.dot(pred[140:],carriergradient[140:])/np.dot(pred[140:],pred[140:]),'rms',np.mean((pred[140:]-carriergradient[140:])**2)**.5)
