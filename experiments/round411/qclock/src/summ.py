import numpy as np,sys,warnings,re,glob
warnings.filterwarnings('ignore')
# usage: summ.py t0 t1 files...   -> one row per run: v, dev=(tick*gamma/w_rest-1), E_c/(gamma E0), P_c/(gamma E0 v), breathing
def row(fn,t0,t1):
    f=open(fn);hd=f.readline();f.close();d=np.loadtxt(fn)
    w=float(hd.split(' w=')[1].split()[0]);t=d[:,0];m=(t>=t0)&(t<=t1)
    if m.sum()<5:return None
    def fit(y):
        tc=t[m].mean();p=np.polyfit(t[m]-tc,y[m],1);return p[0],y[m]-np.polyval(p,t[m]-tc),p
    v,rz,_=fit(d[:,2])
    ph=np.unwrap(np.angle(d[:,14]+1j*d[:,15]));s,rp,_=fit(ph)
    g=1/np.sqrt(1-v*v);tick=-s
    E0=d[0,3]
    Ec=((d[m,3]-d[m,5])/(1-v)).mean()          # assumes the excess is collinear radiation at c
    Pc=v*Ec
    Nc=d[m,7].mean()/d[0,7]
    return dict(v=v,dev=tick/w*g-1,tick=tick,Ec_over_gE0=Ec/(g*E0)-1,Etot=d[m,3].mean()/(g*E0)-1,Ptot=d[m,5].mean()/(g*E0*v)-1,
                Nw1=Nc-1,phres=rp.std(),zres=rz.std(),brA=np.std(np.abs(d[m,14]+1j*d[m,15]))/np.abs(d[m,14]+1j*d[m,15]).mean())
if __name__=='__main__':
    t0,t1=float(sys.argv[1]),float(sys.argv[2])
    print('%-46s %8s %10s %10s %10s %10s %9s'%('run','v','dev','Ec/gE0-1','Ptot/..-1','Nw1-1','phres'))
    for fn in sys.argv[3:]:
        r=row(fn,t0,t1)
        if r is None:continue
        print('%-46s %8.5f %10.2e %10.2e %10.2e %10.2e %9.1e'%(fn.split('/')[-1].replace('.txt',''),r['v'],r['dev'],r['Ec_over_gE0'],r['Ptot'],r['Nw1'],r['phres']))
