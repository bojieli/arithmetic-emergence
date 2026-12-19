"""Known parabolic phase histories through R813 measurement."""
from score import *
def probe(v,w,origin,steps,lo):
    def wave(speed,g):
        rr=np.sqrt(1-(speed/U)**2);y=t-origin
        x=speed*y+.5*g*(speed**2-U**2)*y*y
        phi=w*rr*y+w*speed*rr*g*y*y
        sig=np.outer(np.cos(phi),V[:,0])+np.outer(np.sin(phi),V[:,1])
        x,h,p,q,d=series(x,sig)
        data=regress((x,h,p,q,d),lo)
        hh=[]
        for pad in steps:
            f=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
            z=sig@V
            filt=sosfiltfilt(f,np.pad(z,((pad,pad),(0,0)),mode='reflect'),axis=0)
            ph=phase(hilbert(filt,axis=0)[pad:-pad])
            hh.append(regress((x,ph,p,q,d),lo))
        return data,hh
    f=[wave(0,0)]+[wave(v,g)for g in [0,.0003,-.0003]]
    q=metrics(*(x[0]for x in f))
    out=dict(v=v,origin=origin,lo=lo,rate=q['rateErr'],acc=q['accErr'],hilbert=q['phaseErr'],causal=q['cCausalErr'])
    for i,pad in enumerate(steps):out['pad'+str(pad)]=metrics(*(x[1][i]for x in f))['phaseErr']
    return out
if __name__=='__main__':
    rows=[probe(v,.407,origin,[80,128,192],lo) for v in [.4,.4075,.4435,.4577] for origin in [0,120]for lo in windows]
    vol.write('chirps.csv',rows)
    for z in rows:print(*[round(x,6)for x in z.values()])
