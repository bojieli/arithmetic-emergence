"""Joint resonance exclusion and fixed-torus test, Python 3 plus C++17."""
from pathlib import Path
import tempfile,subprocess,itertools,math,json
root=Path(__file__).resolve().parent
H=.6295882304218697
Q=.8651534144943511
S=10**20
hlo,hhi=6295882304218*10**7,6295882304221*10**7
qlo,qhi=86515341448*10**9,86515341451*10**9
def frequency(r,m,h,q):
    # D scaled by S^2. Both integer square roots enclose the true frequencies.
    D=(r*h)**2+(m*q)**2
    assert D>S*S//5
    A=math.isqrt(529*S*S//100+24*D//5)
    T=D+23*S*S//10
    return math.isqrt(T-(A+1)*S),math.isqrt(T-A*S)+1

def add(A,B,C):
    return A[0]+B[0]-C[1],A[1]+B[1]-C[0]
def mag(x):return max(0,x[0],-x[1]),max(-x[0],x[1])
def verify_root():
    def first(hl,hu,q):
        return add(frequency(1,1,hl,q),frequency(3,1,hl,q),frequency(4,0,hu,q))
    assert first(hhi,hlo,qlo)[1]<0<first(hlo,hhi,qhi)[0]
    out=[]
    for h in [hlo,hhi]:
        a,b=qlo,qhi
        for _ in range(28):
            m=(a+b)//2
            v=first(h,h,m)
            if v[1]<0:a=m
            elif v[0]>0:b=m
            else:break
        assert first(h,h,a)[1]<0<first(h,h,b)[0]
        def second(z,w):return add(frequency(4,0,h,z),frequency(2,3,h,z),frequency(6,3,h,w))
        out.append([second(a,b)[0],second(b,a)[1]])
    assert out[0][1]<0<out[1][0]
    return out

def scan(R):
    ints=range(-R,R+1)
    W={(r,m):(frequency(r,m,hlo,qlo)[0],frequency(r,m,hhi,qhi)[1]) for r in range(1,3*R+1) for m in range(-3*R,3*R+1)}
    candidates=[];fixed=[];pairs=[]
    for a,b in itertools.combinations(range(1,R+1),2):
        for i,j in itertools.product(ints,repeat=2):
            I=W[a+b,i+j]
            u=add(W[a,i],W[b,j],I)
            l1,h1=mag(u)
            if not l1:pairs.append([a,b,i,j])
            fix=(i,j)==(1,-1)
            if l1>S//50 and not fix:continue
            for c in range(1,R+1):
                if c in (a,b):continue
                for k in (ints if l1<=S//50 else (3,)):
                    v=add(I,W[c,k],W[a+b+c,i+j+k])
                    l2,h2=mag(v)
                    low,high=max(l1,l2),max(h1,h2)
                    row=(low,high,[a,b,c],[i,j,k],[(lo+hi)/(2*S) for lo,hi in [u,v]],[a+b+c,i+j+k])
                    if low<=S//50:candidates.append(row)
                    if fix and k==3:fixed.append(row)
    candidates.sort();fixed.sort()
    def nearest(rows):
        row=next(d for d in rows if d[0]>0)
        # separation up to orientation ties
        assert all(d[0]>row[1] or d[0:2]==row[0:2] for d in rows if d[0]>0)
        return row
    def cutoff(t):
        active=[d for d in candidates if d[0]*t<=S]
        assert all(d[1]*t<S for d in active)
        return active
    exact=[d for d in candidates if not d[0]]
    assert len(exact)==4 and all(d[2]==[1,3,2] and d[3][0]==-d[3][1] and abs(d[3][0])==1 and abs(d[3][2])==3 for d in exact)
    return dict(R=R,chains=math.comb(R,2)*(R-2)*(2*R+1)**3,possible_first=pairs,
                exact=exact,nearest=nearest(candidates),fixed_nearest=nearest(fixed),fixed_count=len(fixed),
                near_1280=cutoff(1280),near_640=len(cutoff(640)),near_320=len(cutoff(320)))
def fields():
    cfg=[(64,16,0),(64,32,0),(64,16,1),(128,16,0)]
    out=[]
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'solver'
        subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(root/'spectral.cpp'),'-o',exe],check=True)
        for N,rate,block in cfg:
            text=subprocess.check_output([exe],input=f'{N} {rate} {Q} {H} .005 {block} 1280\n',text=True)
            rows=[list(map(float,s.split())) for s in text.splitlines()]
            E,M=[max(abs(a[k]/rows[0][k]-1) for a in rows) for k in (3,4)]
            print(N,rate,block,rows[-1],E,M,flush=True)
            assert E<1e-7 and M<1e-8
            out.append(dict(N=N,rate=rate,blocked=block,drift_energy=E,drift_charge=M,trace=rows))
    return out
if __name__=='__main__':
    result=dict(scale=S,h_box=[hlo,hhi],q_box=[qlo,qhi],certificate=verify_root(),scans=[scan(r) for r in [6,12,18]])
    for x in result['scans']:print(x['R'],x['nearest'],x['fixed_nearest'],[len(x['near_1280']),x['near_640'],x['near_320']])
    result['field']=fields()
    (root/'results.json').write_text(json.dumps(result,indent=1)+'\n')
