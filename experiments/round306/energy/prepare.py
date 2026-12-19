from grids import search
from correction import *
for n,device in [(48,6),(60,7)]:
    _,N,k,q,scale=search(n)[0]
    step=2*m.pi/N
    ref=Decomposition(n,q*step,k*step,.32)
    beat=ref.free[0,1][1]-ref.free[0,1][0]
    P=round(m.pi/abs(beat))
    periods=sorted({0,*[1<<j for j in range(P.bit_length())],*[P*j//32 for j in range(1,33)]})
    a=1e-7;angle=-cmath.phase(ref.alt)
    amps=[a,.1*a,.1*a*cmath.exp(1j*angle)]
    waves=[]
    frequencies=[]
    for i,j in enumerate((q,k,-2*q-k)):
        theta,r,X=m.eig(step*j,n,1)
        x=amps[i];y=x*r
        waves.append([j,i,3,x.real,x.imag,y.real,y.imag])
        frequencies.append(theta)
    waves.extend([[0,0,0,0.,0.,0.,0.] for _ in range(4)])
    rows=[];lines=[]
    for i,(g,M) in enumerate([(.32,1),(0.,1),(.32,-1),(.32,0)]):
        u=dict(i=i,n=n,N=N,modes=waves,gamma=g,keep=M,theta=frequencies,delta=ref.delta,beat=beat,scale=scale,horizon=P,periods=periods,
               levels=[.25,.50,.75,1,1.25,1.5,1.75,2,2.5,3,1,2],dress=False,forecast=[0.])
        c=test(u,M);u['correction']={k:c[k] for k in ['phase','beat','modal','displacement','uniform']}
        del u['forecast']
        rows.append(u)
        lines.append(' '.join(map(str,[P,i,n,N,g,M]+sum(waves,[]))))
    print(device,n,N,P,rows[0]['correction'])
    Path(f'schedule{device}.json').write_text(json.dumps(rows,indent=2)+'\n')
    Path(f'inputs{device}.txt').write_text('\n'.join(lines)+'\n')
