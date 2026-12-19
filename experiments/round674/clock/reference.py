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
                t,r,d,g=z[:4];a=feat(z[4:]) if full else np.r_[1.,np.zeros(14)]
                if not full:
                    bank=np.einsum('j,jkl->kl',self.m.weights(d),self.m.T[:,:,[0,2,3],0])
                else:
                    bank=np.einsum('j,jkla,a->kl',self.m.weights(d),self.m.T[:,:,[0,2,3]],a)
                model=CubicSpline(np.arange(481),bank)(t+r*self.xx)
                return ((model*g-x)*1e6).ravel()
            y=least_squares(fun,[k,h,275,g],bounds=([k-3,h-.01,250,.7],[k+3,h+.01,305,1.3]),max_nfev=15)
            approaches.append((y.cost,y.x))
        opts=[]
        for cost,init in sorted(approaches,key=lambda p:p[0])[:3]:
            q=least_squares(lambda z:fun(z,True),np.r_[init,np.zeros(4)],bounds=(np.r_[init[0]-3,h-.01,250,.7,[-1.1]*4],np.r_[init[0]+3,h+.01,305,1.3,[1.1]*4]),max_nfev=50)
            opts.append((q.cost,q.x))
        opts.sort(key=lambda p:p[0])
        t,r,d,g,u,v,w,z=opts[0][1]
        a,b=complex(u,v),complex(w,z)
        c=self.m.weights(d)@self.m.F
        y=c@even(a,b)[:5]
        template=CubicSpline(np.arange(481),self.m.obs(d)[:,1]@feat([u,v,w,z]))(t+r*self.xx)
        return t,r,d,g,a-b,a+b,y,y-c[0],fit(template),np.sqrt(opts[1][0]/opts[0][0])
def make():
    rng=np.random.default_rng(674)
    metadata=[]
    data=[]
    for j in range(5):
        t=rng.uniform(0,120);step=rng.uniform(.8,1.25);g=rng.uniform(.8,1.2)
        raw=np.load(P/f'data/spatial_case{j}.npz')['raw']
        y=CubicSpline(np.arange(len(raw)),raw)(t+step*np.arange(289))*g
        metadata.append((t,step,g,fit(y[:,1])))
        data.append(y[:,[0,2,3]])
    return metadata,data
def main():
    truth,data=make()
    results=[]
    for cal in [False,True]:
        m=Reference(cal)
        for i,x in enumerate(data):
            pred=m.predict(x)
            results.append([cal,i,*pred])
    with open('predictions.csv','w') as f:
        out=csv.writer(f);out.writerow('prior case offset cadence D g L R y bias center_omega residual_ratio'.split());out.writerows(results)
    params=json.load(open(P/'sealed.json'))['cases']
    rates=list(csv.DictReader(open(P/'scores.csv')))[:5]
    with open('reference.csv','w') as f:
        out=csv.writer(f);out.writerow('prior case t step step_ppm gain D amp y bias center_omega_ppm residual_ratio'.split())
        for cal,i,t,r,d,g,L,R,y,b,om,ratio in results:
            t0,r0,g0,f0=truth[i];c=params[i]
            fields=[cal,i,t-t0,r0,(r/r0-1)*1e6,g-g0,d-c['distance'],max(abs(L-complex(*c['left'])),abs(R-complex(*c['right']))),y-float(rates[i]['trueY']),b-float(rates[i]['trueBias']),(om/f0-1)*1e6,ratio]
            out.writerow(fields);print(*fields)
if __name__=='__main__':main()
