"""Replay terminal readout and spatial-control costs from an aggregate archive."""
import math,hashlib,json
from pathlib import Path
from gpu import configs,pairs
from routes import table
def cosine(k):return math.cos(math.tau*min(k%5,(-k)%5)/5)
def angular(c,j):
    m=min(range(3),key=lambda i:abs(cosine(i)-c))
    return m if j>=0 else -m%5
def decode(values,handed):
    c,j,c1,cm1=values
    oriented=c1 if handed==1 else cm1
    return dict(temporal=angular(c,handed*j),reversed=angular(c,-handed*j),
                pilot=min(range(5),key=lambda k:math.hypot(c-cosine(k),oriented-cosine(k-1))))
def center_error(R,axis,i):
    xyz=[]
    for j in range(3):
        angles=[math.atan2(r[i+2*j+1],r[i+2*j]) for r in R]
        xyz.append(sum(math.remainder(b-a,math.tau) for a,b in zip(angles,angles[1:]))*30/math.tau)
    target=[21/(3**.5) if axis==3 else 21*(j==axis) for j in range(3)]
    return math.dist(xyz,target)
def cost(mode,M=150):
    if mode==99:sites=M**3;internal=3*sites;boundary=0
    elif mode==0:sites=internal=boundary=0
    else:
        r=5*abs(mode);sites=internal=boundary=0
        for y in range(-r,r+1):
            for z in range(-r,r+1):
                l=r*r-y*y-z*z
                if l>=0:
                    n=2*math.isqrt(l)+1;sites+=n;internal+=3*(n-1);boundary+=6
    return dict(spatial_sites=sites,site_fraction=sites/M**3,internal_bonds=internal,boundary_bonds=boundary,
                switched_fraction=internal/(3*M**3),edge_time_fraction=internal/(3*M**3)*.4)
def load(name):
    D={}
    for l in Path(name).read_text().splitlines():
        r=tuple(map(float,l.split()))
        assert len(r)==52 and all(map(math.isfinite,r))
        D.setdefault(tuple(map(int,r[:4])),[]).append(r)
    for row in D.values():
        assert [r[4] for r in row]==[0,10,20,30,40,43,50,60]
    return D
def trial(key,R):
    axis,a,b,mode=key;r=R[-1]
    channels=[r[j]/math.sqrt(r[7]*r[8]) for j in (9,10,11,12)]
    pred=decode(channels,-1);target=a*b%5
    dot=r[[9,11,31,32,12][-target%5]]
    error2=(r[7]+r[8]-2*dot)/r[7];assert error2>=-1e-10
    error=math.sqrt(max(0.,error2))
    assert r[41]==r[42]==0
    assert r[40]>0 and r[43]>0
    assert abs((r[44]+r[45])-r[34])<1e-10
    assert abs((r[46]+r[47])-r[35])<1e-10
    assert r[45]==(r[44] if mode>0 else 0)
    if abs(mode)>100:assert r[36]==r[37]==r[48]==r[50]==0
    H,E,W,A,G,B=r[34:40]
    assert abs(W)<=A+1e-11 and abs(G)<=B+1e-11
    assert r[40]<=r[43] and abs(r[48])<=r[50]+1e-10 and abs(r[49])<=r[51]+1e-10
    residual=max(abs((q[35]-q[34]-q[36]-q[38])/q[34]) for q in R)
    pilot=center_error(R,axis,17);signal=center_error(R,axis,23)
    frac=min(r[7]/r[5],r[8]/r[6]);ret=min(r[7]/R[0][5],r[8]/R[0][6])
    transport=max(pilot,signal)<=2.1 and frac>.5 and ret>.25
    ok=pred['temporal']==target and error<.1 and transport
    return dict(axis=axis,a=a,b=b,mode=mode,target=target,pred=pred,obs=channels,error=error,
                ref_displacement_error=pilot,signal_displacement_error=signal,aperture_fraction=frac,
                aperture_retention=ret,ref_tag_gain=r[5]/R[0][5],sig_tag_gain=r[6]/R[0][6],
                transport=transport,success=ok,balanced_success=ok and residual<.01,
                combined_start=H,signal_start=r[44],ancillary_start=r[45],signal_end=r[46],ancillary_end=r[47],
                signal_switch_net=r[48]/r[44],signal_route_net=r[49]/r[44],signal_switch_absolute=r[50]/r[44],
                signal_route_absolute=r[51]/r[44],combined_gross_in_signal_units=(A+B)/r[44],
                signal_residual=(r[46]-r[44]-r[48]-r[49])/r[44],
                ancillary_residual=(r[47]-r[45]-(W-r[48])-(G-r[49]))/r[44],
                energy_fractional_change=(E-H)/H,switch_net=W/H,switch_absolute=A/H,
                route_net=G/H,route_absolute=B/H,balance_residual=(E-H-W-G)/H,
                peak_balance_residual=max(abs((q[35]-q[34]-q[36]-q[38])/q[34]) for q in R),
                reflections=int(r[40])*2,
                moved_sites=int(r[43])*2,mean_difference=math.sqrt(r[16]/max(r[29],1e-99)))
def summarize(D,axis,mode):
    trials=[trial(k,r) for k,r in D.items() if k[0]==axis and k[3]==mode]
    n=len(trials)
    hits={name:sum(t['pred'][name]==t['target'] for t in trials) for name in ('temporal','pilot','reversed')}
    out=dict(axis=axis,mode=mode,N=n,hits=hits,cost=cost(abs(mode)%100),mask=cost(0 if abs(mode)>100 else abs(mode)),transport=sum(t['transport'] for t in trials),
             faithful=sum(t['error']<.1 for t in trials),joint=sum(t['success'] for t in trials),strong=sum(t['balanced_success'] for t in trials),
             min_aperture=min(t['aperture_fraction'] for t in trials),
             min_sign=min(abs(t['obs'][1]) for t in trials if t['target']),
             min_switch_absolute=min(t['switch_absolute'] for t in trials),trials=trials)
    for name in ('error','peak_balance_residual','switch_absolute','route_absolute','combined_gross_in_signal_units',
                 'reflections','moved_sites','sig_tag_gain','mean_difference'):
        out['worst_'+name]=max(t[name] for t in trials)
    print('%d %3d | %d %d %d %d %d /%d | err %.4g aperture %.4g | sw %.4g gate %.4g drift %.4g | gross %.3g reflections %d'%(
         axis,mode,hits['temporal'],hits['pilot'],out['transport'],out['faithful'],out['joint'],n,out['worst_error'],out['min_aperture'],
         out['worst_switch_absolute'],out['worst_route_absolute'],out['worst_peak_balance_residual'],
         out['worst_combined_gross_in_signal_units'],out['worst_reflections']))
    return out
if __name__=='__main__':
    for line in Path('preregister.sha256').read_text().splitlines():
        sha,f=line.split()
        assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    table()
    D=load('samples.txt')
    assert set(D)=={k[:4] for k in configs()}
    groups=list(dict.fromkeys((k[0],k[3]) for k in D))
    Path('results.json').write_text(json.dumps([summarize(D,*g) for g in groups],indent=1,allow_nan=False)+'\n')
