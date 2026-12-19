from profile_test import *
import subprocess
sys.path.insert(0,'../../round791/uniform')
from init import data
def run(q,h,dt,cut=False):
    r,A,w=load(q)
    L=round(950/h)
    x=np.arange(L)*h
    A[:,0]-=1
    cs=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([A[:3][::-1],A]))
    a=cs(np.minimum(x,r[-1]))
    m=(a[:,0]*weights).sum(1)/25
    tail=m[-1]*r[-1]
    m[x>r[-1]]=tail/x[x>r[-1]]
    a[:,0]-=(a[:,0]*weights).sum(1)[:,None]/25
    def window(y):
        t=np.clip(y,0,1)
        return t**3*(10+t*(-15+6*t))
    a*=window((480-x)/80)[:,None,None]
    a[:,3:]*=window((280-x)/80)[:,None,None]
    if cut:a*=window((96-.712768189823743*x)/16)[:,None,None]
    a[:,0]+=m[:,None]
    z=np.zeros((2,13,5,L))
    z[0]=a[:,0].T[:,None,:]
    for j in range(1,5):
        y=2*(a[:,2*j-1]+1j*a[:,2*j]).T[:,None,:]*np.exp(4j*np.pi*j*np.arange(5)/5)[None,:,None]
        z[0]+=y.real;z[1]+=j*w*y.imag
    cl=(lookup[:,None]*5+np.arange(5)).ravel()
    rep=np.unique(cl,return_index=True)[1]
    idx=cl[data('tour')[0][rep]]
    wt=np.bincount(cl)/125
    raw=subprocess.check_output(['./evo',str(L),str(h),str(dt)],input=idx.astype('i').tobytes()+wt.tobytes()+z.tobytes())
    tr=np.frombuffer(raw,'d').reshape(-1,9)
    taper=.5*np.pi/100*np.sin(np.pi*np.clip((x-300)/100,0,1))
    ext=2*np.pi*tail*tail*h*np.sum(taper[1:]/x[1:])
    for start,end in [(0,384),(192,384)]:
        a=tr[4*start:4*end+1]
        E,S,I,H,Y,D,Q,U,V=np.trapezoid(a,axis=0)/(len(a)-1)
        change=(a[-1,5]-a[0,5])/(end-start)
        print(q,h,dt,int(cut),start,E+ext,'ppm',*(np.array([S-E-ext,I-E-ext/3,S-I-2*ext/3,S-E+change+H+Y,I-E-H/3,change,H-ext,Y+2*ext,Q-S,U-S,V])*1e6/(E+ext)),flush=True)
if __name__=='__main__':
    q=sys.argv[1]
    for h,dt in [(1,.125),(1,.0625),(.5,.0625)]:run(q,h,dt)
    run(q,1,.0625,True)
