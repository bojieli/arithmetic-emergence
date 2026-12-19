import numpy as np,sys,warnings
warnings.filterwarnings('ignore')
def load(fn):
    hd=open(fn).readline(); return hd,np.loadtxt(fn)
def fit(t,y,m):
    p=np.polyfit(t[m]-t[m].mean(),y[m],1); r=y[m]-np.polyval(p,t[m]-t[m].mean()); return p[0],r
def analyse(fn,t0,t1,wrest=None):
    hd,d=load(fn);w=float(hd.split(' w=')[1].split()[0]);E0=float(hd.split(' E=')[1].split()[0])
    t=d[:,0];m=(t>=t0)&(t<=t1)
    v,_=fit(t,d[:,2],m)
    A=d[:,14]+1j*d[:,15];ph=np.unwrap(np.angle(A))
    s,res=fit(t,ph,m);tick=-s
    g=1/np.sqrt(1-v*v)
    # window momentum / energy -> v_P
    vP=(d[m,12]/d[m,10]).mean(); vPt=(d[m,5]/d[m,3]).mean(); vE,_=fit(t,d[:,4],m); vw,_=fit(t,d[:,9],m)
    amp=np.abs(A); _,r1=fit(t,amp,m); _,r2=fit(t,d[:,7],m)
    Er=d[m,3].mean()/d[0,3]
    out=dict(v=v,gamma=g,tick=tick,wrest=w,ratio=tick/w,pred=1/g,dev=(tick/w)*g-1,vE=vE,vEw1=vw+v,phres=res.std(),vP=vP,vPtot=vPt,
      Etot_over_gE0=Er/g-1,Ptot_over_gE0v=d[m,5].mean()/(g*d[0,3]*v)-1,breathA=r1.std()/amp[m].mean(),breathN=r2.std()/d[m,7].mean(),
      Nw=d[m,7].mean()/d[0,7]-1)
    return out
if __name__=='__main__':
    t0=float(sys.argv[1]);t1=float(sys.argv[2])
    for fn in sys.argv[3:]:
        o=analyse(fn,t0,t1)
        print(fn.split('/')[-1],' '.join('%s=%.6g'%(k,v) for k,v in o.items()))
