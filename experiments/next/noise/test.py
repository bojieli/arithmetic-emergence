"""Reproduce the real-space experiment and evaluate the exact Gaussian averages."""
import csv,io,math,subprocess,tempfile
from pathlib import Path
p=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'walk'
    subprocess.run(['clang++','-std=c++17','-O3',str(p/'walk.cpp'),'-o',str(exe)],check=True)
    rows=list(csv.DictReader(io.StringIO(subprocess.check_output([exe],text=True))))
s=.05
def mixed(rho,ctrl='composite',sigma=.05):
    # Conditional mean Bloch matrix for i.i.d. residual rotations, then average common angle
    kappa=math.exp(-.5*(1-rho)*(math.pi*sigma)**2)
    terms=[]
    for j in range(7):
        a=math.tau*j/7
        c=-kappa*math.cos(a);sn=-kappa*math.sin(a)
        x,y,z=0.,0.,1.
        phases=[0.] if ctrl=='single' else [0.,math.tau/3 if ctrl=='composite' else 0.,0.]
        for f in phases:
            u,v=math.cos(f),math.sin(f);d=u*x+v*y
            x,y,z=(c*x+(1-c)*u*d+sn*v*z,c*y+(1-c)*v*d-sn*u*z,c*z+sn*(u*y-v*x))
        ker=1+2*sum(math.cos(k*a)*math.exp(-.5*rho*(math.pi*sigma*k)**2) for k in range(1,4))
        terms.append((1-z)*ker/14)
    return math.fsum(terms)**64
def exact(condition,ctrl):
    if condition.startswith("rho"):return mixed(int(condition[3:])*.01,ctrl)
    if condition=='detuned':return None
    if condition=='independent':
        return ((1+math.exp(-(math.pi*s)**2*(1 if ctrl=='single' else 3)/2))/2)**64
    def success(u):
        if ctrl=='composite':return 1-math.sin(u)**6
        return math.cos((1 if ctrl=='single' else 3)*u)**2
    if condition=='perfect':return 1.
    if condition=='fixed':return success(.05*math.pi/2)**64
    # x = pi*relative error. Fourier degree <= 3*m. 2*degree+1 samples suffice.
    m=64 if condition=='global' else 1
    d=3*m; M=2*d+1
    z=[]
    for i in range(M):
        x=2*math.pi*i/M
        kernel=1+2*math.fsum(math.cos(k*x)*math.exp(-.5*(k*math.pi*s)**2) for k in range(1,d+1))
        z.append(success(x/2)**m*kernel/M)
    return math.fsum(z)**(64//m)
for r in rows:
    pred=exact(r['condition'],r['control'])
    r['prediction']=pred
    if pred is not None:
        assert abs(float(r['success'])-pred)<max(1e-10,6*float(r['se'])),r
assert len(rows)==33
def closed(rho):
    r=math.exp(-.5*(math.pi*s)**2)
    contrast=(15*r**(3-2*rho)+r**(3+6*rho))/16 + 3*(r**(2-2*rho)-r**(2+2*rho))/8
    return ((1+contrast)/2)**64
assert max(abs(closed(i/1000)-mixed(i/1000)) for i in range(1001))<1e-12
assert abs(mixed(1)-exact('layer','composite'))<1e-12
assert abs(mixed(0)-exact('independent','composite'))<1e-12
lo,hi=0.,1.
for _ in range(40):
    mid=(lo+hi)/2
    if mixed(mid)>mixed(0,'single'):hi=mid
    else:lo=mid
print('Crossing bracket',lo,hi)
for f in (.65,.70):
    print(f,mixed(f))
with (p/'results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print((p/'results.csv').read_text())
