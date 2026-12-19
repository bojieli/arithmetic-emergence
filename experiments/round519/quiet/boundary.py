from journey import *
from lock import dip,allm
from cal import predict
import subprocess
original=subprocess.check_output
def override(args,**kw):
    args[0]='./matched'
    kw['input']+=extra
    return original(args,**kw)
def job(w,L,dt,S,v,D,times,k,followup=120):
    global extra
    T=round(2*S+D+max(times))+followup
    t=np.arange(round(T/dt)+2)*dt
    a=np.zeros_like(t);u=a.copy();z=a.copy()
    for delay in times:
        for i,q in enumerate([1,-2,1]):
            x=t-i*S-delay;b=2*np.pi/D
            a+=q*np.where((x>0)&(x<D),2/D*np.sin(.5*b*x)**2,0)*v/len(times)
            z+=q*np.where(x>0,np.where(x>D,x-D/2,(.5*x*x+(np.cos(b*x)-1)/(b*b))/D),0)*v/len(times)
            u+=q*np.where(x>0,np.where(x>D,1.,(x-np.sin(b*x)/b)/D),0)*v/len(times)
    monop=u*u/2-(z*a+u*u)/3
    data=np.load(f'native_{w}_4.npz')
    Q=(1-data['X'][-1].mean())*data['r'][-1]
    extra=np.array(Q).tobytes()+np.stack([monop,z,u],axis=1).tobytes()
    subprocess.check_output=original
    run([],S,w,0,0,1,dt,L,T,style='rest')
    subprocess.check_output=override
    start=time.time()
    run(times,S,w,D,v,1,dt,L,T,style=k)
    print(k,w,L,dt,S,v,D,T,time.time()-start,flush=True)
if __name__=='__main__':
    w=float(sys.argv[1])
    job(w,500,.05,700,.02,160,dip,'dipmatch',2100)
    for L in ([500,700] if len(sys.argv)>2 else [500]):
        job(w,L,.05,2100,.008,160,allm,'allmatch',2100)
        job(w,L,.05,2100,.008,2005,[0],'allwmatch',2100)
