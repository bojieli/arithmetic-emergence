"""R790 fixed-frequency comparison at both radial resolutions."""
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid as integ
c=.712768189823743; Q=.8879636367810232
D=200; t=np.arange(761)
def estimate(y,start):
    x=(t-t[start:].mean())/100
    u=np.column_stack((np.ones_like(t),x,x*x*.5))
    ph=2*.407*t[:,None]
    C=np.column_stack((u,u*np.sin(ph),u*np.cos(ph)))
    def fit(v,design):
        return np.linalg.lstsq(design[start:],v[start:],rcond=None)[0][2]*100.
    reference=integ(integ(2*c**3*Q/(D-y)**2,initial=0),initial=0)
    a=fit(y,C)
    return np.array([a,fit(y,u),a/fit(reference,C)])
def main():
    d={}
    for dr,root in [(2,Path('../../round789/volume')),(1,Path('.'))]:
        for name in (['tour','xy'] if dr==2 else ['tour','xy','uniform']):
            f=root/f'{name}_pair200_.04_760_{dr}.txt'
            if not f.exists():
                print('unavailable',f)
                continue
            v=np.loadtxt(f).reshape(761,2,3,10)
            assert np.all(v[:,:,:,0]==t[:,None,None]) and np.all(v[:,:,:,2]==[32,40,44]) and np.isfinite(v).all()
            data=[]
            for lo in (560,600):
                for j,R in enumerate((32,40,44)):
                    y=v[:,0,j]-v[:,1,j]
                    p,b=estimate(y[:,3],lo),estimate(y[:,6],lo)
                    print(dr,name,lo,R,'P and B aMicro bareMicro K',*np.round(np.r_[p,b],9))
                    d[dr,name,lo,R]=np.stack([p,b])
                    data.append([p[2]-1,b[2]-1])
            e=np.array(data)
            print(dr,name,'RMS K-1 across both windows P B, R40 then all radii',*np.sqrt((e[1::3]**2).mean(0)),*np.sqrt((e**2).mean(0)))
    for lo in (560,600):
        for R in (32,40,44):
            ratios={}
            for dr in [2,1]:
                if all((dr,n,lo,R)in d for n in ('xy','tour')):
                    ratios[dr]=d[dr,'xy',lo,R]/d[dr,'tour',lo,R]
                    print(dr,lo,R,'XY/tour ratio P,a bare K and B,a bare K',*np.round(ratios[dr].ravel(),9))
            if len(ratios)==2:
                delta=100*(ratios[1]/ratios[2]-1)
                print(lo,R,'refinement change percent P,a bare K and B,a bare K',*np.round(delta.ravel(),8),'pass P B',*list(abs(delta[:,0])<2))
    nchecked=0
    for row in Path('../../round797/centers/full.txt').read_text().splitlines()[1:]:
        law,dist,dr,lo,method,kind,R,a,K,*_=row.split()
        if method!='fixed' or kind not in ('pos','both') or int(dist)!=D: continue
        key=int(dr),law,int(lo),int(R)
        if key not in d:continue
        assert np.max(abs(d[key][int(kind=='both'),[0,2]]-np.array([a,K],float)))<1e-8
        nchecked+=1
    assert nchecked==2*len(d), (nchecked,len(d))
    print("R797 fixed-frequency cross-check passed on", nchecked, "estimates")
if __name__=='__main__': main()
