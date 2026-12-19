import sys
sys.path.insert(0,'../../round996/neutral')
from forecast import *
from trajectory import path
from scipy.integrate import cumulative_simpson
def get(r):
    root='' if r==1014 else '../../round996/neutral/'
    return np.array([np.fromfile(f'{root}{r}{s}.dat').reshape(721,13,125) for s in ['plus','minus']])
def quantities(x,pos,v,step):
    m=x.mean(2)
    f=interp(m[:,:11],pos)
    rate=(1+f)*np.sqrt(1-v*v)-1
    pc=age(rate)
    a=age(m[:,5])
    charged=x[:,5]-m[:,5,None]
    W=charged.reshape(721,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
    k=lambda dz:m[:,np.nonzero(q==dz)[0][0]]
    impulse=lambda d:-c*age((8*(k(d)-k(-d))-(k(2*d)-k(-2*d)))/(12*d))[680]
    vel=np.array([impulse(d) for d in [1,2,4,8]])
    local=-c*age((m[:,-1]-m[:,-2])/(2*step))[680]
    sim=cumulative_simpson(m[:,5],initial=0)
    rms=lambda y:np.mean(abs(y)**2)**.5
    return np.array([fit(a)*1e6,m[period,5].mean()*1e6,a[680]*1e6,fit(pc)*1e6,pc[680]*1e6,fit(pc-age(np.sqrt(1-v*v)-1))*1e6,*vel,local,fit(sim-a)*1e6]),np.array([rms(W[period])*1e6,rms(charged[period])*1e6])
if __name__=='__main__':
    pos,v,y=trajectory(False)
    data={}
    np.set_printoptions(precision=9,linewidth=250)
    print('fixed age fit, ordinary mean, A680, R945 path total fit, path A680, path scalar weighted fit, impulses stride 1 2 4 8 h, simpson rate correction')
    for r in [969,990,1014,985]:
        a,b=get(r)
        h=.04 if r in [969,990] else .02
        z,q0=quantities(a,pos,v,h)
        u,q1=quantities(b,-pos,-v,h)
        odd=.5*(z-u);even=.5*(z+u)
        data[r]=np.array([odd,even])
        print(r,'plus',z,'minus',u)
        print(r,'odd',odd,'even',even)
        print(r,'late W2, nonuniform RMS plus/minus',q0,q1,'odd/even',quantities((a-b)/2,pos,v,h)[1],quantities((a+b)/2,pos,v,h)[1])
    for label,a,b in [('coarse A−B',969,990),('fine A−B',1014,985),('A fine−coarse',1014,969),('B fine−coarse',985,990)]:
        print(label,'odd then even',data[a]-data[b])
    print('fine vs coarse absolute gap ratio odd/even',abs((data[1014]-data[985])/(data[969]-data[990])))
    for r in [969,990,1014,985]:
        a,b=get(r)
        for d in [2,4,8]:
            u,w=[path(z.mean(axis=2),d)for z in [a,b]]
            print(r,d,'point path vFit, total rate fit ppm odd/even',.5*(u-w)[[2,4]],.5*(u+w)[[2,4]])
