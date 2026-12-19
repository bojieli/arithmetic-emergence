"""Measured zero-gradient injection: smooth time warp fixing both recording boundaries."""
from score import *
from scipy.interpolate import CubicSpline
def calibrate(m):
    base=current(m,'0')
    a=np.loadtxt(str(base)+'.txt')
    bank=open_bank(str(base)+'.npy')
    rows=[]
    for k,col in vol.columns.items():
        x=a[:,col]
        y=vol.sample(bank,x)
        orig=series(x,y)
        cs=CubicSpline(t,y,axis=0)
        for lo in windows:
            zero=regress(orig,lo)
            v=zero['v']
            def warp(g):return t+g*v*t*(t-240)
            def perturb(g):
                t1=warp(g)
                s=series(x,cs(t1))
                return regress(s,lo)
            p=perturb(.0003)
            n=perturb(-.0003)
            row=dict(k=m,lo=lo,tr=k)
            for name,role,i in [('c','w',1),('causal','wc',2),('charge','wq',3)]:
                measured=(p[name]-n[name])/.0006
                pred=v*zero[role]
                # Compare after warping the unperturbed phase itself. Resolve estimator bias
                # separately from deviations in physical phase novelty along the track.
                if i==2:
                    # causal phase can only be evaluated from frame 23
                    cs1=CubicSpline(t[23:],orig[i][23:])
                else:cs1=CubicSpline(t,orig[i])
                def alt(g):
                    z=list(orig)
                    z[i]=cs1(warp(g))
                    return regress(z,lo)[name]
                truth=(alt(.0003)-alt(-.0003))/.0006
                row[name+'Gain']=measured/pred
                row[name+'Warp']=truth/pred
                row[name+'Bias']=(measured-truth)/pred
            rows.append(row)
    return rows
if __name__=='__main__':
    data=[row for m in tags for row in calibrate(m)]
    vol.write('injection.csv',data)
    for z in data:
        if z['tr'] in ['K55','axis']:print(*list(z.values())[:3],*[round(q,7)for q in list(z.values())[3:]])
