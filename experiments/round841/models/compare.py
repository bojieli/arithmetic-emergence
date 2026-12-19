from model import *
def variants():
    for lo,hi in [(40,200),(60,180),(40,140),(100,200),(40,240)]:
        for clock in ['causal','hilbert','raw']:
            for tracker in ['primary','charge','mass','mid']:
                if hi==240 and tracker=='mid':continue
                yield lo,hi,clock,tracker
def evaluate():
    fits=[];scores=[];observed=[]
    for lo,hi,clock,tracker in variants():
        h=dict(lo=lo,hi=hi,clock=clock,tracker=tracker)
        rows=records(lo,hi,clock,tracker)
        for i,z in enumerate(rows):
            # ratio loss per squared velocity and square-root effective speed
            observed.append(dict(**h,**z,loss=(1-z['r'])/z['x'],ueff=z['v']/np.sqrt(1-z['r']**2)))
        for name,(F,inv) in laws.items():
            for typ in ['free','anchor','boost','two']:
                a,b=fit(rows,name,typ)
                err=[];dv=[]
                for i,z in enumerate(rows):
                    x,v,r=z['x'],z['v'],z['r']
                    y=F(a*x+b*x*x)
                    xi=2*inv(r)/(a+np.sqrt(a*a+4*b*inv(r)))
                    e=y-r;d=U*np.sqrt(xi)-v
                    err.append(e);dv.append(d)
                    scores.append(dict(**h,name=name,typ=typ,**z,pred=y,error=e,dv=d))
                err=np.array(err);dv=np.array(dv)
                for subset,indices in [('boost',slice(1,6)),('kick',slice(6,None)),('lowkick',slice(6,9)),('highkick',slice(9,None))]:
                    e=err[indices];d=dv[indices]
                    fits.append(dict(**h,name=name,typ=typ,a=a,b=b,subset=subset,rms=np.sqrt(np.mean(e**2)),peak=max(abs(e)),mean=np.mean(e),dvmax=max(abs(d)),dvmean=np.mean(d)))
    save('fits',fits);save('scores',scores);save('observed',observed)
    return fits,scores,observed
if __name__=='__main__':
    fits,scores,obs=evaluate()
    primary=lambda z:z['lo']==40 and z['hi']==200 and z['clock']=='causal' and z['tracker']=='primary'
    print('tag mode v r  no-shift error (1-r)/x ueff')
    for z in obs:
        if primary(z):print(z['tag'],z['mode'],*(f"{q:.7f}"for q in (z['v'],z['r'],1-z['r'],z['loss'],z['ueff'])))
    print('name type a b subset rms peak mean dvmax dvmean')
    for z in fits:
        if primary(z) and z['subset'] in ['boost','kick']:print(z['name'],z['typ'],*(f"{z[k]:.7f}" for k in ['a','b']),z['subset'],*(f"{z[k]:.7f}" for k in ['rms','peak','mean','dvmax','dvmean']))
    print('kick anchor sensitivity RMS range, peak error range, #lowest RMS')
    for test,sel in [('windows',lambda z:z['clock']=='causal' and z['tracker']=='primary'),('phase',lambda z:z['lo']==40 and z['hi']==200 and z['tracker']=='primary'),('tracker',lambda z:z['lo']==40 and z['hi']==200 and z['clock']=='causal'),('full',lambda z:True)]:
        for typ in ['anchor','two']:
            f=[z for z in fits if z['typ']==typ and z['subset']=='kick' and sel(z)]
            rms=np.array([[z['rms'] for z in f if z['name']==n]for n in laws])
            for i,name in enumerate(laws):
                g=[z for z in f if z['name']==name]
                print(test,typ,name,len(g),*(f'{func(z[k] for z in g):.7f}' for k in ['rms','peak'] for func in [min,max]),sum(np.argmin(rms,axis=0)==i))
    print('primary 40-200 alternate v contrasts and low-kick required changes for anchor')
    for tag in ['weak','mixed','pure']:
        for mode in ['.18','.32']:
            t=[z for z in scores if z['lo']==40 and z['hi']==200 and z['clock']=='causal' and z['typ']=='anchor' and z['tag']==tag and z['mode']==mode]
            a=[z for z in t if z['tracker']=='primary']
            print(tag,mode,'tracker spread',np.ptp([z['v'] for z in t]),'required',*(f"{z['dv']:.7f}"for z in a))
