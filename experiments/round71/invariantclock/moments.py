"""Phase, cancellation and spatial concentration diagnostics."""
import cmath,math
def one(series,j):
    assert len(series)==1812 and j in (0,3)
    ins=[];ext=[];allc=[];cancellation=[];outside=[];contribution=[];angle=[]
    for t in range(151):
        v=series[t*12+j:t*12+j+9]
        i=complex(v[0],v[1]);o=complex(v[6],v[7]);z=i+o
        assert abs(i)<=v[2]+1e-7 and abs(o)<=v[8]+1e-7 and v[8]>=0 and v[2]>0 and abs(z)>0
        ins.append(i);ext.append(o);allc.append(z)
        mass=v[2]+v[8]
        cancellation.append(abs(z)/mass);outside.append(v[8]/mass)
        contribution.append(abs(o)/abs(z));angle.append(abs(cmath.phase(i/z)))
    def unwrap(C):
        q=[cmath.phase(C[0])]
        for x,y in zip(C,C[1:]):q.append(q[-1]+cmath.phase(y/x))
        return q
    q=unwrap(allc);r=unwrap(ins)
    increments=[y-x for x,y in zip(q,q[1:])]
    A=min(map(abs,allc))/abs(allc[0]);lo=min(increments);hi=max(increments)
    return q,r,dict(omega=(q[-1]-q[0])/60,min_ratio=A,min_step=lo,max_step=hi,
                    min_coherence=min(cancellation),max_exterior_mass=max(outside),max_exterior_magnitude=max(contribution),
                    max_exterior_angle=max(angle),min_interior_ratio=min(map(abs,ins))/abs(ins[0]),
                    support_ok=min(cancellation)>.5 and max(outside)<.25,
                    continuous=A>.25 and lo>0 and hi<math.pi/2)
def pair(r,j):
    A,I,P=one(r[662:2474],j);B,J,S=one(r[2474:4286],j)
    diff=[y-x for x,y in zip(A,B)]
    peak=max(map(abs,diff));inside=max(abs(y-x) for x,y in zip(I,J))
    post=max(map(abs,diff[115:]))
    if r[3]==20000:assert peak<1e-9
    return dict(reference=P,signal=S,max_lag=peak,post_lag=post,final_lag=diff[-1],interior_lag=inside,
                clock_pass=peak<.15 and P['continuous'] and S['continuous'],
                support_pass=P['support_ok'] and S['support_ok'])
def summarize(trials,name):
    masks=[t[name] for t in trials]
    arms=[m[k] for m in masks for k in ('reference','signal')]
    return dict(clock=sum(m['clock_pass'] for m in masks),
                combined=sum(t['balanced_success'] and t[name]['clock_pass'] for t in trials),
                robust=sum(t['balanced_success'] and t[name]['clock_pass'] and t[name]['support_pass'] for t in trials),
                lag=max(m['max_lag'] for m in masks),interior_lag=max(m['interior_lag'] for m in masks),
                cancellation_ratio=min(a['min_coherence'] for a in arms),outside=max(a['max_exterior_mass'] for a in arms),
                external_fraction=max(a['max_exterior_magnitude'] for a in arms),external_angle=max(a['max_exterior_angle'] for a in arms),
                min_radius=min(a['min_ratio'] for a in arms),min_step=min(a['min_step'] for a in arms),max_step=max(a['max_step'] for a in arms))
