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
def displacement(R,axis,i):
    xyz=[]
    for j in range(3):
        angles=[math.atan2(r[i+2*j+1],r[i+2*j]) for r in R]
        xyz.append(sum(math.remainder(b-a,math.tau) for a,b in zip(angles,angles[1:]))*30/math.tau)
    target=[21/(3**.5) if axis==3 else 21*(j==axis) for j in range(3)]
    return math.dist(xyz,target),sum(u*v for u,v in zip(xyz,target))/(21*60)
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
        assert len(r)==50 and all(map(math.isfinite,r))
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
    core,radius=divmod(mode,100)
    assert 0<r[40]<r[43] and core<r[41]<=2*core+1
    assert 0<r[42]<=2*(2*core+1)**2+core**2
    if not radius:assert r[36]==r[37]==r[44]==r[46]==r[48]==0
    H,E,W,A,G,B=r[34:40]
    assert abs(W)<=A+1e-11 and abs(G)<=B+1e-11
    X,Y,U,V,L,K=r[44:50]
    eps=1e-9
    assert abs(X)<=U+eps and abs(Y)<=V+eps and abs(W-X)<=L+eps and abs(G-Y)<=K+eps
    assert A<=U+L+eps and B<=V+K+eps and abs(A-U-L)<eps
    residual=max(abs((q[35]-q[34]-q[36]-q[38])/q[34]) for q in R)
    (pilot,vp)=displacement(R,axis,17);(signal,vs)=displacement(R,axis,23)
    frac=min(r[7]/r[5],r[8]/r[6]);ret=min(r[7]/R[0][5],r[8]/R[0][6])
    transport=max(pilot,signal)<=2.1 and frac>.5 and ret>.25
    ok=pred['temporal']==target and error<.1 and transport
    return dict(axis=axis,a=a,b=b,mode=mode,target=target,pred=pred,obs=channels,error=error,
                ref_displacement_error=pilot,signal_displacement_error=signal,aperture_fraction=frac,
                aperture_retention=ret,ref_tag_gain=r[5]/R[0][5],sig_tag_gain=r[6]/R[0][6],
                transport=transport,success=ok,balanced_success=ok and residual<.01,ref_speed=vp,signal_speed=vs,
                exterior_switch_net=X/H,exterior_route_net=Y/H,exterior_switch_absolute=U/H,exterior_route_absolute=V/H,
                core_switch_absolute=L/H,core_route_absolute=K/H,regional_gross=(L+K+U+V)/H,
                energy_fractional_change=(E-H)/H,switch_net=W/H,switch_absolute=A/H,
                route_net=G/H,route_absolute=B/H,balance_residual=(E-H-W-G)/H,
                peak_balance_residual=max(abs((q[35]-q[34]-q[36]-q[38])/q[34]) for q in R),
                exterior_moves=int(r[40]),max_coord=.2*r[41],max_distance=.2*math.sqrt(r[42]),
                moved_sites=int(r[43]),mean_difference=math.sqrt(r[16]/max(r[29],1e-99)))
def summarize(D,axis,mode):
    trials=[trial(k,r) for k,r in D.items() if k[0]==axis and k[3]==mode]
    n=len(trials)
    hits={name:sum(t['pred'][name]==t['target'] for t in trials) for name in ('temporal','pilot','reversed')}
    out=dict(axis=axis,mode=mode,N=n,hits=hits,mask=cost(mode%100),core_cells=mode//100,transport=sum(t['transport'] for t in trials),
             faithful=sum(t['error']<.1 for t in trials),joint=sum(t['success'] for t in trials),strong=sum(t['balanced_success'] for t in trials),
             min_aperture=min(t['aperture_fraction'] for t in trials),
             min_sign=min(abs(t['obs'][1]) for t in trials if t['target']),
             min_switch_absolute=min(t['switch_absolute'] for t in trials),trials=trials)
    for name in ('error','peak_balance_residual','switch_absolute','route_absolute','regional_gross','max_distance','max_coord','exterior_route_absolute','exterior_switch_absolute',
                 'exterior_moves','moved_sites','sig_tag_gain','mean_difference'):
        out['worst_'+name]=max(t[name] for t in trials)
    print('%d %3d | %d %d %d %d %d /%d | err %.4g aperture %.4g | sw %.4g gate %.4g drift %.4g | gross %.3g outside %.3g'%(
         axis,mode,hits['temporal'],hits['pilot'],out['transport'],out['faithful'],out['joint'],n,out['worst_error'],out['min_aperture'],
         out['worst_switch_absolute'],out['worst_route_absolute'],out['worst_peak_balance_residual'],
         out['worst_regional_gross'],out['worst_exterior_route_absolute']))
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
