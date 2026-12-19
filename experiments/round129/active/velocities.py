"""All axial representatives at fixed velocities. Compare to low-limit charge."""
from run import *
target=gamma*E3/E2
out=[]
for n in (8,16,32,64,128,256):
    k=K/n**2
    speed=sqrt((1+K-k+.04*k)*E2/Z)
    for r in (1,2):
        for j in (-2,-1,0,1,2):
            center=2*pi*n*j
            def state(p):return wave(5,r,n,p+center)
            def rootq(b):
                lo,hi=-.15*n,.15*n
                if state(lo)['velocity']>b*speed or state(hi)['velocity']<b*speed:return None
                for _ in range(55):
                    x=.5*(lo+hi)
                    if state(x)['velocity']<b*speed:lo=x
                    else:hi=x
                return (lo+hi)*.5
            p0=rootq(0.);w0=state(p0)
            for beta in (0,.5,-.5,.68,-.68,.9,-.9):
                p=rootq(beta)
                row=dict(n=n,r=r,j=j,beta=beta,p=p)
                if p is not None:
                    t=state(p)
                    ratio=t['ratio'];omega=t['omega']
                    row.update(ratio=ratio,fixed_action=ratio*omega/(w0['omega']*w0['ratio']),
                        phase=ratio*omega/(omega-(p-p0)*t['velocity']),
                        old=t['full'],energy_error=ratio/(target*(1-beta*beta))-1)
                out.append(row)
for n in (8,16,32,64,128,256):
    v=[a for a in out if a['n']==n and a['p'] is not None]
    print(n,len(v),max(abs(a['energy_error']) for a in v),max(abs(a['phase']/target-1) for a in v),
          max(abs(a['fixed_action']/sqrt(1-a['beta']**2)-1) for a in v))
(root/'velocities.json').write_text(json.dumps(out,indent=2)+'\n')
