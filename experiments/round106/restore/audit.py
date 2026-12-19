from refine import *
import detector
def audit():
    rows=[]
    for (n,c),ids in config.items():
        for i in (6,12):
            data=reference(n,c,i)
            # Retain the active arrival gates, but replace the charged component by its B-only control.
            out=[(k,d,restore(d)) for k,d in data.items()]
            lookup=dict((k,v) for k,d,v in out)
            null=ungated=wrong=0;lags=[]
            for (j,a,b),d,(tA,tB,series) in out:
                if a<0 or b<0:continue
                charge=lookup[j,-1,b][2]['full'][0]
                null+=decision(charge,series['full'][2])[1]!=None
                ungated+=decision(charge,tB+2)[1]!=None
                t,k=decision(series['full'][0],series['full'][2])
                if t!=None:lags.append(t-tA)
            rows.append(dict(n=n,c=c,i=i,null=null,null_without_A=ungated,minlag=min(lags),maxlag=max(lags)))
    # Change only the subsequent projected impulse filter, leaving arrival inversion fixed.
    sensitivity=[]
    data=reference(400,100,6)
    nominal=detector.h
    for delta in (0,1.e-5,1.e-4,1.e-3,.01):
        detector.weights.cache_clear();detector.h=nominal*(1+delta)
        joint=good=0;alarmed=0
        for (j,a,b),d in data.items():
            tA,tB,u=restore(d)
            s,g,gate=u['full']
            t,k=decision(s,gate)
            if min(a,b)<0:alarmed+=decision(s,8 if tB==None else tB+2)[1]!=None
            elif k==a*b%5:
                good+=1;joint+=error(g,t,100)<.02
        sensitivity.append(dict(delta=delta,good=good,joint=joint,open_false=alarmed))
    detector.h=nominal;detector.weights.cache_clear()
    return dict(nulls=rows,mismatch=sensitivity)
if __name__=='__main__':
    x=audit();print(x)
    Path('audit.json').write_text(json.dumps(x,indent=1)+'\n')
