from ratios import *
import os,sys
sys.path.insert(0,str(P.resolve()))
from empirical import Response,update,feat,even,known
class Reference:
    def __init__(self,cal):
        cwd=os.getcwd()
        os.chdir(P)
        self.m=Response()
        if cal:update(self.m,*known(),1,3)
        os.chdir(cwd)
        self.xx=np.arange(289)
        self.f=CubicSpline(np.arange(481),self.m.T.transpose(1,0,2,3))
        center=self.m.obs(275)[:,[0,2,3],0].mean(axis=1)
        self.omega=fit(center)
        self.seed=CubicSpline(np.arange(481),center)
    def predict(self,x):
        x0=x.mean(axis=1)
        h=fit(x0)/self.omega
        raw=self.seed(np.arange(121)[:,None]+self.xx*h)
        score=(raw@x0)/np.linalg.norm(raw,axis=1)
        cand=find_peaks(np.r_[-np.inf,score,-np.inf])[0]-1
        approaches=[]
        for k in cand:
            g=raw[k]@x0/(raw[k]@raw[k])
            def fun(z,full=False):
                t,r,d,g=z[:4];a=feat(z[4:8]) if full else np.r_[1.,np.zeros(14)]
                if not full:
                    bank=np.einsum('j,jkl->kl',self.m.weights(d),self.m.T[:,:,[0,2,3],0])
                else:
                    bank=np.einsum('j,jkla,a->kl',self.m.weights(d),self.m.T[:,:,[0,2,3]],a)
                if full:
                    step=t+r*self.xx+z[8]*((self.xx-144)**2-144**2)/288
                    gain=np.array([1+z[9],1+z[10],1])
                else:step=t+r*self.xx;gain=1.
                model=CubicSpline(np.arange(481),bank)(step)*gain
                return ((model*g-x)*1e6).ravel()
            y=least_squares(fun,[k,h,275,g],bounds=([k-3,h-.01,250,.7],[k+3,h+.01,305,1.3]),max_nfev=15)
            approaches.append((y.cost,y.x))
        opts=[]
        for cost,init in sorted(approaches,key=lambda p:p[0])[:3]:
            q=least_squares(lambda z:fun(z,True),np.r_[init,np.zeros(7)],bounds=(np.r_[init[0]-3,h-.01,250,.7,[-1.1]*4,[-.005]*3],np.r_[init[0]+3,h+.01,305,1.3,[1.1]*4,[.005]*3]),max_nfev=50)
            opts.append((q.cost,q.x))
        opts.sort(key=lambda p:p[0])
        t,r,d,g,u,v,w,z,drift,gl,gr=opts[0][1]
        a,b=complex(u,v),complex(w,z)
        c=self.m.weights(d)@self.m.F
        y=c@even(a,b)[:5]
        template=CubicSpline(np.arange(481),self.m.obs(d)[:,1]@feat([u,v,w,z]))(t+r*self.xx+drift*((self.xx-144)**2-144**2)/288)
        return t,r,d,g,a-b,a+b,y,y-c[0],fit(template),drift,gl,gr
