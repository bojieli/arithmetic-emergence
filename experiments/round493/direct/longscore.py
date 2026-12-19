from score import *
from longer import freshjob
t=np.arange(401)*.5
for job in freshjob():
 w,v,h,dt,style=job
 if not v:continue
 z,W,x,xc=field(job)
 rest=field((w,0,h,dt,style))[1][:,len(z)//2,0]
 ph0=np.unwrap(np.angle(rest))
 for mode,pos in [('peak',x),('centroid',xc)]:
    for start,end in [(0,60),(60,120),(120,200),(0,200)]:
        use=(t>=start)&(t<=end)
        speed,offset=np.polyfit(t[use],pos[use],1)
        track=speed*t+offset
        phi=np.unwrap(np.angle(CubicSpline(z,W[:,:,0],axis=1)(track).diagonal()))
        rate=lambda y:np.polyfit(t[use],y[use],1)[0]
        diff=rate(phi)/rate(ph0)-np.sqrt(1-speed**2)
        print(w,h,dt,mode,start,end,speed,diff)
