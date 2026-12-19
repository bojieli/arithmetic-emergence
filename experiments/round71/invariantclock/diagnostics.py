"""Fixed operational clock and terminal tag diagnostics."""
import math
def clock(series):
    assert len(series)==302
    q=[complex(x,-y/math.sqrt(1.3)) for x,y in zip(series[::2],series[1::2])]
    A=[abs(z) for z in q]
    raw=[math.atan2(z.imag,z.real) for z in q]
    d=[math.remainder(b-a,math.tau) for a,b in zip(raw,raw[1:])]
    unwrapped=[raw[0]]
    for v in d:unwrapped.append(unwrapped[-1]+v)
    out=dict(min_increment=min(d),max_increment=max(d),min_radius=min(A)/A[0],max_radius=max(A)/A[0],
             omega=sum(d)/60,continuous=min(d)>0 and max(d)<math.pi/2 and min(A)>.25*A[0])
    return unwrapped,out
def clock_pair(r):
    pilot,P=clock(r[58:360]);signal,S=clock(r[360:662])
    lag=[a-b for a,b in zip(signal,pilot)]
    k=max(range(len(lag)),key=lambda i:abs(lag[i]))
    post=max(map(abs,lag[115:]))
    return dict(clock_ref=P,clock_signal=S,phase_error=abs(lag[k]),phase_time=.4*k,lag_final=lag[-1],
                post_error=post,post_ok=P['continuous'] and S['continuous'] and post<.15,
                clock_ok=P['continuous'] and S['continuous'] and abs(lag[k])<.15)
def tag(r,target,decode):
    A=[1,r[54]/r[7],r[55]/r[7],r[55]/r[7],r[54]/r[7]]
    H=[0,r[56]/r[7],r[57]/r[7],-r[57]/r[7],-r[56]/r[7]]
    test=decode([A[target],H[target],A[(target+1)%5],A[(target-1)%5]],-1)
    D=math.sqrt(r[7]*r[8]);L=-target%5
    c=r[[9,11,31,32,12][L]]/D
    j=r[49+L if L else 10]/D
    rho=math.sqrt(r[8]/r[7]);coh=math.hypot(c,j)
    assert coh<=1+1e-11
    return dict(ideal_C=A[target],ideal_J=H[target],ideal_temporal=test['temporal'],ideal_pilot=test['pilot'],
                ideal_all=sum(decode([A[k],H[k],A[(k+1)%5],A[(k-1)%5]],-1)['temporal']==k for k in range(5)),
                gain=rho,coherence=coh,angle=math.atan2(j,c),gain_sq=(1-rho)**2,
                shape_sq=2*rho*max(0,1-coh),phase_sq=2*rho*(coh-c),gain_corrected=math.sqrt(max(0,2-2*c)),
                gain_phase_corrected=math.sqrt(max(0,2-2*coh)))
