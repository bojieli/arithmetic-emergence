from midpoint import *
from increments import gap
sys.path.insert(0,'../../round1072/tracker')
from jitter import get
def track(n,e,q,w,B,width):
 t,y,h,x,v,A,rawx,use,ramp,f=get(n,q,e,width)
 corr=v*(rawx-x)
 a=y+.046*h+corr
 hi=len(t)-8*(n==970)
 hdr=f'{n} {e} {q} {width}'
 s=830 if n in (947,1066) else 880 if n==1062 else 440
 r=a[s:hi]*1e6
 p=(a[:hi]-(B[:hi]-t[:hi]))*1e6
 gains=[rises(r,k)[0] for k in (1,15,31,63)]
 print(hdr,'jitter prefix max t, flat rises',np.round([p.max(),p.argmax(),*gains],4))
 if n in (947,1062,1066):
    L=(np.mean(w.W(450))-450)*1e6
    z=a*1e6
    excess=z[450]-L
    second=z[s:]-z[450]-L
    U=np.c_[y+corr,h]*1e6
    u=np.array([U[450],U[-81:].mean(0)-U[450]])-[L,0]
    print(hdr,'jitter mid + late mean + peak + t + cmin + dc(mid)',np.round([excess,second[-81:].mean(),second.max(),s+second.argmax(),fit(u)[0],corr[450]*1e6],4))
 if width==45:
    g,l,r=gap(w,t,t+a,1)
    print(hdr,'jitter ramp peaks',[(int(lo),round(float(g[int(lo):int(hi)].max()),3))for lo,hi,v in w.knots])
if __name__=='__main__':
 for n in [945,947,970,1062,1066]:
    for e in [.008,.004]:
        w=Wave(n,e)
        B=w.best(w.times)[1]
        for q in 'lmp':
            for width in [45,21,65]:
                try:track(n,e,q,w,B,width)
                except FileNotFoundError:continue
