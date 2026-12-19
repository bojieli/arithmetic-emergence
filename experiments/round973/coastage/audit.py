from age import *
def audit(e):
    p,b=point(e)
    i=np.arange(480,681)
    t=np.arange(721)
    noNeutral=p-b
    sudden=-1e6*e*e*np.maximum(t-300,0)/2
    fprime=np.clip((t-225)/150,0,1)
    f=fprime**3*(10+fprime*(-15+6*fprime))
    u=150*fprime**4*(2.5+fprime*(-3+fprime))+np.maximum(t-375,0)
    # quadratic point age by parts
    from numpy.polynomial import Polynomial
    poly=Polynomial([0,0,0,10,-15,6])
    int2=150*(poly*poly).integ()(fprime)+np.maximum(t-375,0)
    secondOrder=e**2*1e6*(.5*int2-u*f)
    print(e,'480–680 full point, quadratic, sudden, kinetic only',np.mean([p[i],secondOrder[i],sudden[i],noNeutral[i]],1))
    vals=[]
    for q in 'lmp':
        a=actual(q,1,e,720)[:,1:]
        m=finite(q,1)[:721,1:]*e*e*1e6
        vals.append([a-p[:721,None],a-m,a-sudden[:,None],a-noNeutral[:721,None]])
        z=trace(q)['age']
        chk=np.load(f'../../round946/impulse/high/{V.tags[q]}_0.5_0.0625_1520.npz')['x'][2,2:,:1081].sum(0)
        print(q,'overlap discrepancy max thru1072 then max later',np.max(abs(z-chk)[:1073]),np.max(abs(z-chk)[1073:]))
    v=np.array(vals)
    for lo,hi in [(0,175),(225,375),(375,480),(480,680)]:
        z=v[:,:,lo:hi+1]
        print(lo,hi,'raw,corr RMS full point finite sudden kinetic-only',show(np.mean(z**2,(0,2))**.5))
for e in [.004,.008]:audit(e)
