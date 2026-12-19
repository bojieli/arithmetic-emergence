"""Audit of neutral pair energy and conditioning. Python 3 stdlib only."""
import math,itertools,cmath,random
from decimal import Decimal as D,getcontext
from pathlib import Path
import json
getcontext().prec=62
terms=70
mom=[4**n*math.comb(2*n,n)*sum(math.comb(n,j)**2*math.comb(2*j,j) for j in range(n+1)) for n in range(terms+1)]
a=mom[1]; b=mom[2]-2*a*a; c=mom[3]+7*a**3-6*a*mom[2]
assert (a,b,c)==(24,288,8448)
def series(s):
    # S, S - s S'
    x=1/s**2
    t=u=D(0)
    for i in reversed(range(terms+1)):
        t=t*x+mom[i]
        u=u*x+(2*i+1)*mom[i]
    return t,u
def Uof(s):return s/series(s)[0]
def root(U):
    l,r=U,U+12
    for _ in range(175):
        t=(l+r)/2
        if Uof(t)<U:l=t
        else:r=t
    s=(l+r)/2
    v,w=series(s)
    slope=v*v/w
    q=(12/U)**2
    err=(r-l)+U*q**(terms+1)/(1-q)
    assert err<D('1e-48')
    return s,slope
def clocks(U,nominal):
    s,p=root(U)
    return dict(contact=p,root=s,curvature=nominal*(s-U*p)/48)
def offset(U,level):return U+a/U+(b/U**3 if level>=4 else 0)+(c/U**5 if level>=6 else 0)
def low_order_shift(s,U,A,order):return A*(offset(U,order)-s)
def round_binary(x,digits):
    exp=math.floor(math.log2(float(x)))
    if x < D(2)**exp:exp-=1
    unit=D(2)**(exp-digits+1)
    return (x/unit).to_integral_value()*unit
def test(n):
    U=D(8*n);h=D(1)/n;A=U/(2*h*h)
    data=clocks(U,U)
    s=data['root']
    massErr=D('.01');speedErr=D('.01')
    lo=max((1-massErr)**2-1,1/(1+speedErr)**2-1)
    hi=min((1+massErr)**2-1,1/(1-speedErr)**2-1)
    # Errors in positive subtraction magnitude S
    ref=dict(mass_stability=-1/(A*s),joint_lower=lo/(A*s),joint_upper=hi/(A*s),absolute_lower=lo/A,absolute_upper=hi/A)
    # Mismatch in actual magnitude of attraction U, keeping A and S fixed
    def binding_error(d):return Uof(s-d/A)/U-1
    binding=dict(mass_stability=binding_error(-1),mass_lower=binding_error((1+massErr)**2-1),
                 mass_upper=binding_error((1-massErr)**2-1))
    controls=[]
    for eps in [D(x) for x in ('-0.01','-1e-8','0','1e-10','1e-8','0.01')]:
        true=U*(1+eps)
        # keep A nominal unless re-normalizing explicitly
        z=clocks(true,U)
        same=A*(s-z['root'])
        exact_norm=true/(2*h*h)
        item=dict(eps=eps,frozen_m2=1+same,tracked_m2=1,
                  speed_frozen_norm=z['curvature'].sqrt(),
                  speed_tracked_norm=(z['curvature']*true/U).sqrt())
        for order in (2,4,6):
            shift=low_order_shift(z['root'],true,exact_norm,order)
            item['m2_'+str(order)]=1+shift
            if 1+shift>0:
                item['worst_mass_error_'+str(order)]=abs((1+shift).sqrt()-1)
                item['worst_speed_error_'+str(order)]=abs(1/(1+shift).sqrt()-1)
        controls.append(item)
    rounded={}
    for j in (24,53):
        rounded[str(j)]=dict(full_m2=1+A*(round_binary(s,j)-s),
                             small_m2=1+A*(round_binary(s-U,j)-(s-U)))
    # neutral reference residual from round 17 and 18 numerical runs
    if n in checks:
        shift,prob=checks[n]
        assert abs(float(s-U)-shift)<1e-13 and abs(float(data['contact'])-prob)<1e-13
    return dict(n=n,U=U,h=h,amplification=A*s,ref=ref,binding=binding,controls=controls,
                computed_shift=s-U,contact=data['contact'],rounded=rounded)
# 6 pairs of shift and coincidence probability copied from
# round17/interactions and round18/rotor, first row at each U.
checks={4: (0.7590470390208872, 0.9756978176138574), 8: (0.37610654810154476, 0.9940885067110132), 16: (0.1876375753397042, 0.9985319279747286), 32: (0.09376717382398526, 0.9996335877466795), 64: (0.046877146007340754, 0.9999084346904258), 128: (0.02343776822840499, 0.9999771110305671)}
rows=[test(n) for n in (4,8,16,32,64,128,256,512,1024,4096)]
for d in rows:
    control=d['controls'][2]
    print(d['n'],*[float(x) for x in (d['ref']['mass_stability'],d['ref']['joint_lower'],d['binding']['mass_stability'],control['m2_4'],control['m2_6'],d['rounded']['24']['full_m2'],d['rounded']['24']['small_m2'])])
def bond_trial(U,L,k,B,rng):
    # Dirichlet relative cube. Test sum of two phase squares per bond.
    V=list(itertools.product(range(-L,L+1),repeat=3))
    mid=(0,0,0)
    edges=[]
    for i in V:
        for d in range(3):
            if i[d]==L:continue
            j=tuple(x+int(d==a) for a,x in enumerate(i))
            theta=(k[d]+B*(-i[1],i[0],0)[d])/2
            edges.append((i,j,theta))
    f={i:float(i==mid) for i in V}
    for _ in range(120):
        r={i:0. for i in V}
        for i,j,_ in edges:
            r[i]+=2*f[j]
            r[j]+=2*f[i]
        t=U+r[mid]
        r[mid]=t
        f={i:r[i]/t for i in V}
    assert min(f.values())>0
    g={i:complex(rng.gauss(0,1),rng.gauss(0,1)) for i in V}
    diag={i:0. for i in V}
    walk=norm=0.
    for i,j,theta in edges:
        diag[i]+=2*f[j]/f[i]
        diag[j]+=2*f[i]/f[j]
        walk+=-4*math.cos(theta)*(g[i].conjugate()*g[j]).real
        for sig in (-1,1):
            norm+=abs(math.sqrt(f[j]/f[i])*g[i]-cmath.exp(1j*sig*theta)*math.sqrt(f[i]/f[j])*g[j])**2
    expected=walk+math.fsum((t-U*(i==mid))*abs(g[i])**2 for i in V)
    err=abs(norm/expected-1)
    max_diag=max(abs(diag[i]-(t-U*(i==mid)))/t for i in V)
    assert max(err,max_diag)<2e-13
    return dict(U=U,L=L,B=B,k=k,rel_energy_error=err,scaled_diagonal_error=max_diag)
rng=random.Random(124923)
bonds=[bond_trial(U,3,[rng.uniform(-math.pi,math.pi) for _ in range(3)],m*math.pi/6,rng)
       for U in (32,128,1024) for m in range(7)]
out=dict(coeff=[a,b,c],rows=rows,bonds=bonds)
Path(__file__).with_name('results.json').write_text(json.dumps(out,default=float,indent=2)+'\n')
