import numpy as np,sys,warnings
warnings.filterwarnings('ignore')
# sliding-window dev(t): windows of length W starting at t0..t1 step S
def devs(fn,W=150,S=50,ta=100,tb=400):
    f=open(fn);hd=f.readline();f.close();d=np.loadtxt(fn);t=d[:,0]
    w=float(hd.split(' w=')[1].split()[0]);ph=np.unwrap(np.angle(d[:,14]+1j*d[:,15]));out=[]
    for a in np.arange(ta,tb-W+1e-9,S):
        m=(t>=a)&(t<=a+W);p=np.polyfit(t[m]-t[m].mean(),ph[m],1);q=np.polyfit(t[m]-t[m].mean(),d[m,2],1);v=q[0]
        out.append((a+W/2,v,-p[0]/w*(1/np.sqrt(1-v*v))-1))
    return np.array(out)
if __name__=='__main__':
    W=float(sys.argv[1]);ta=float(sys.argv[2]);tb=float(sys.argv[3])
    for fn in sys.argv[4:]:
        o=devs(fn,W,50,ta,tb)
        print('%-44s v=%.4f dev: '%(fn.split('/')[-1][:-4],o[:,1].mean())+' '.join('%+.1e'%x for x in o[:,2])+'   range %.1e'%(o[:,2].max()-o[:,2].min()))
