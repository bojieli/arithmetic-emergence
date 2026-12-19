import numpy as np,sys
def load(fn):
    hd=open(fn).readline()
    d=np.loadtxt(fn)
    return hd,d
def tick(d,t0,t1):
    t=d[:,0];A=d[:,14]+1j*d[:,15]
    ph=np.unwrap(np.angle(A));m=(t>=t0)&(t<=t1)
    p=np.polyfit(t[m],ph[m],1);res=ph[m]-np.polyval(p,t[m])
    return -p[0],res.std()
if __name__=='__main__':
    for fn in sys.argv[1:]:
        hd,d=load(fn);w=float(hd.split(' w=')[1].split()[0])
        T=d[-1,0]
        om,rs=tick(d,T*0.2,T)
        print(fn,'w_prof=%.9f w_meas=%.9f rel=%.3e phase-res-std=%.2e  dN/N=%.2e  dE/E=%.2e  |A| rel range=%.2e'%(w,om,om/w-1,rs,d[-1,1]/d[0,1]-1,d[-1,3]/d[0,3]-1,(np.hypot(d[:,14],d[:,15]).max()-np.hypot(d[:,14],d[:,15]).min())/np.hypot(d[:,14],d[:,15]).mean()))
