from run import *
import subprocess,tempfile
def tangent():
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/response'
        subprocess.run(['c++','-O3','-std=c++17','adjoint.cpp','-o',exe],check=True)
        tab=list(map(float,subprocess.check_output([exe]).split()))
    assert len(tab)==8*16*5
    d0=records(400,0);d1=records(400,1)
    vals=[]
    scale=2*tau*1.01*400/.4
    for key in d0:
        j,a,b=key
        if min(a,b)<0:continue
        t,k=decide(d0[key][0]);lag=t-j-9
        assert 1<=lag<=16
        pred=fsum(tab[5*(16*j+r-1)+a] for r in range(max(1,lag-7),lag+1))/8
        base=fmean(d0[key][2][t-7:t+1])
        obs=fmean(d1[key][2][t-7:t+1])-base
        vals.append(dict(j=j,a=a,b=b,lag=lag,pred=pred,obs=obs,
                   pass_predict=abs((base+pred)*scale-1)<.02,pass_observed=abs((base+obs)*scale-1)<.02))
    p=[r['pred'] for r in vals];q=[r['obs'] for r in vals]
    dot=lambda x,y:fsum(a*b for a,b in zip(x,y))
    rel=sqrt(fsum((x-y)**2 for x,y in zip(p,q))/dot(q,q))
    corr=dot(p,q)/sqrt(dot(p,p)*dot(q,q))
    summary=dict(relative_rms=rel,cosine=corr,predicted_rms=sqrt(fmean(x*x for x in p)),observed_rms=sqrt(fmean(x*x for x in q)),
             pass_match=sum(r['pass_predict']==r['pass_observed'] for r in vals))
    print(summary)
    return dict(summary=summary,rows=vals)
if __name__=='__main__':Path('tangent.json').write_text(json.dumps(tangent(),indent=1)+'\n')
