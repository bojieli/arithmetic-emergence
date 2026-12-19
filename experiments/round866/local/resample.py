"""Exploratory phase-grid comparison. Compare after interpolation at matched cycle readings."""
from intrinsic import *
from scipy.interpolate import PchipInterpolator
def compare():
    banks={key:get(*key)[1]for key in keys}
    w=np.polyfit(t[40:201],L.ticks(L.track(banks['0','0'],t,24)[:,1:])[:,1][40:201],1)[0];h=(S.U/w)**2
    rows=[]
    for rep,tt in [(-1,t)]+[(rep,tt)for end,rep,tt in masks()if end==240]:
        for k in ['.40','.48']:
            q=[]
            for g in ['0','.0003','-.0003']:
                z=L.track(banks[k,g],tt,24)
                x=z[:,0];p=L.ticks(z[:,1:])[:,1]
                assert p[-1]>62 and np.min(np.diff(p))>0
                q.append((x,p))
            phi=np.arange(140,622)/10
            for variant in ['linear','pchip']:
                curves=[(np.interp(phi,p,x)if variant=='linear'else PchipInterpolator(p,x)(phi),phi) for x,p in q]
                for lo,hi in [(14,62),(20,56)]:
                    for kind,(s,a) in zip(['plain','harm'],quantify(curves,lo,hi)):
                        rows.append(dict(k=k,rep=rep,name=variant,kind=kind,lo=lo,s=s,A=a,H=-a-2*s*s,err=-a/(h+2*s*s)-1))
    write('matched.csv',rows)
    for k in ['.40','.48']:
        for name in ['linear','pchip']:
            for lo in [14,20]:
                for kind in ['plain','harm']:
                    x=[z for z in rows if z['k']==k and z['name']==name and z['lo']==lo and z['kind']==kind]
                    err=np.array([z['err']for z in x[1:]])
                    print(k,name,lo,kind,round(100*x[0]['err'],4),round(x[0]['H'],5),round(np.median([z['H']for z in x[1:]]),5),np.round(100*np.percentile(err,[5,50,95]),3),sum(abs(err)<.02))
if __name__=='__main__':compare()
