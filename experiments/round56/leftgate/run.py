"""Replay terminal readout and spatial-control costs from an aggregate archive."""
import math,hashlib,json
from pathlib import Path
from gpu import configs,pairs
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
def left_endpoint(a,b):
    # Follow the twelve directed powers with the left multiplication cocycle.
    x=[3,4,2];z=[0]*3
    for j in range(3):
        e=(j+1)%3;f=(j+2)%3
        for i,n in ((e,a),(f,b),(e,-a),(f,-b)):
            v=(i+1)%3;w=(i+2)%3
            z[v]=(z[v]-3*n*x[w])%5;z[w]=(z[w]+3*n*x[v])%5
            x[i]=(x[i]+n)%5
    assert x==[3,4,2] and len(set(z))==1
    return z[0]
def cost(mode):
    N=150**3
    if mode<=0:return dict(addressed=N,moved=N,moved_fraction=1.,seam_per_unit=0,max_jump=.4)
    radius=5*mode;addressed=moved=seams=0
    for i in range(-radius,radius+1):
        for j in range(-radius,radius+1):
            r2=radius**2-i*i-j*j
            if r2<0:continue
            length=2*math.isqrt(r2)+1
            addressed+=length
            if length>1:moved+=length;seams+=1
    return dict(addressed=addressed,moved=moved,moved_fraction=moved/N,seam_per_unit=seams,max_jump=.2*(2*radius))
def load(filename):
    rows={}
    for line in Path(filename).read_text().splitlines():
        r=list(map(float,line.split()))
        assert len(r)==34 and all(map(math.isfinite,r))
        rows.setdefault(tuple(map(int,r[:4])),[]).append(r)
    for R in rows.values():assert [r[4] for r in R]==[0,10,20,30,40,43,50,60]
    return rows
def group(D,axis,mode):
    hand=1 if mode<0 else -1
    cases=pairs if axis==0 else [(1,b) for b in range(-2,3)]
    details=[]
    for a,b in cases:
        if mode==0:
            z=(-left_endpoint(a,b))%5
            key=axis,1,z-5 if z>2 else z,mode
        else:key=axis,a,b,mode
        R=D[key];r=R[-1];scale=math.sqrt(r[7]*r[8])
        obs=[r[j]/scale for j in (9,10,11,12)]
        prediction=decode(obs,hand)
        target=a*b%5
        ref_error=center_error(R,axis,17);sig_error=center_error(R,axis,23)
        ref_ok=ref_error<=2.1 and r[7]/r[5]>.5 and r[7]/R[0][5]>.25
        sig_ok=sig_error<=2.1 and r[8]/r[6]>.5 and r[8]/R[0][6]>.25
        # Diagnostic only, never used for readout.
        dot=r[[9,11,31,32,12][hand*target%5]]
        error_sq=(r[7]+r[8]-2*dot)/r[7]
        assert error_sq>=-1e-10
        max_change=max(abs(x[6]/x[5]-1) for x in R)
        if mode==0:
            assert max_change<1e-10 and r[16]<1e-20 and error_sq<1e-10
        details.append(dict(a=a,b=b,obs=obs,prediction=prediction,label=target,
              ref_error=ref_error,signal_error=sig_error,reference_ok=ref_ok,signal_ok=sig_ok,
              shape_error=math.sqrt(max(0,error_sq)),signal_fraction=r[8]/r[6],signal_retention=r[8]/R[0][6],
              neutral_error_in_initial_tag_units=math.sqrt(r[16]/R[0][5]),peak_relative_tag_change=max_change))
    summary=dict(axis=axis,mode=mode,cost=cost(mode),N=len(cases),
        hits={method:sum(x['label']==x['prediction'][method] for x in details) for method in ('temporal','reversed','pilot')},
        all_arms_transported=sum(x['reference_ok'] and x['signal_ok'] for x in details),
        faithful=sum(x['shape_error']<.1 for x in details),max_shape_error=max(x['shape_error'] for x in details),
        max_neutral_error=max(x['neutral_error_in_initial_tag_units'] for x in details),
        max_tag_change=max(x['peak_relative_tag_change'] for x in details),
        min_fraction=min(x['signal_fraction'] for x in details),trials=details)
    summary['joint_success']=summary['N']==summary['hits']['temporal']==summary['all_arms_transported']==summary['faithful']
    print(axis,mode,summary['N'],*summary['hits'].values(),summary['all_arms_transported'],summary['faithful'],*['%.4g'%summary[j] for j in ('max_shape_error','max_neutral_error','max_tag_change','min_fraction')])
    return summary
def main():
    assert hashlib.sha256(Path('preregister.md').read_bytes()).hexdigest()==Path('preregister.sha256').read_text().split()[0]
    D=load('samples.txt')
    assert set(D)=={cfg[:4] for cfg in configs()}
    out=[group(D,axis,mode) for axis,mode in sorted({(k[0],k[3]) for k in D})]
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
