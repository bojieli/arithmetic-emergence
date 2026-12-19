"""Read the document, compile the local Hermitian solver and verify its eigenvectors."""
import subprocess,tempfile,cmath,math,json,hashlib
from pathlib import Path
from itertools import product
B=math.tau/5
def dot(v,w):return sum(a.conjugate()*b for a,b in zip(v,w))
def act(v,x,y,r,a,b,inverse=False):
    if inverse:return [cmath.exp(-1j*(a*x+b*y+B*r*b*i))*v[(i-a)%5] for i in range(5)]
    return [cmath.exp(1j*(a*x+b*y+B*r*b*(i+a)))*v[(i+a)%5] for i in range(5)]
def solve(x,y,k,r):
    solver.stdin.write(f'{x} {y} {k} {r}\n');solver.stdin.flush()
    row=list(map(float,solver.stdout.readline().split()))
    assert len(row)==15
    v=[complex(a,b) for a,b in zip(row[5:10],row[10:])]
    residual=[(4+4*k-row[0])*z for z in v]
    for a,b,c in ((2,1,1),(-1,2,1),(1,0,k),(0,1,k)):
        for inv in (False,True):
            residual=[z-c*w for z,w in zip(residual,act(v,x,y,r,a,b,inv))]
    assert max(map(abs,residual))<2e-12 and abs(dot(v,v)-1)<1e-12
    return row[:5],v
def post(v,x,y,r):
    xx=dot(v,act(v,x,y,r,1,0));yy=dot(v,act(v,x,y,r,0,1))
    return abs(xx)**2,abs(yy)**2
def loops(v,x,y,r):
    errors=[];ps=[];full=[];projected=[]
    for a,b in product(range(-2,3),repeat=2):
        w=v[:];scalar=1
        # Apply a matrix product to a column in reverse factor order.
        for i,j in ((0,-b),(-a,0),(0,b),(a,0)):
            for _ in range(abs(i+j)):
                step=(int(math.copysign(1,i)) if i else 0,int(math.copysign(1,j)) if j else 0)
                w=act(w,x,y,r,*step)
                scalar*=dot(v,act(v,x,y,r,*step))
        z=dot(v,w)
        errors.append(abs(z-cmath.exp(1j*B*r*a*b)))
        assert abs(scalar.imag)<1e-13 and scalar.real>=-1e-15
        full.append(round(cmath.phase(z)/B/r)%5==a*b%5)
        projected.append((a*b)%5==0)
        if a==b==1:ps.append(abs(scalar)**2)
    assert max(errors)<1e-12
    return dict(max_complex_error=max(errors),full_correct=sum(full),projected_zero_phase_correct_at_best=sum(projected),unit_projected_power=ps[0])
def test(k,r):
    grid=[];low=[]
    for i,j in product(range(-20,21),repeat=2):
        x=B*i/41;y=B*j/41
        bands,v=solve(x,y,k,r)
        grid.append((bands[0],x,y))
        if bands[0]<=1+1e-12:low.append(max(post(v,x,y,r)))
    best=min(grid)
    q0=(r*2*B/5,r*B/5)
    ref=solve(*q0,k,r)[0][0]
    best=min(best,(ref,*q0))
    for h in range(24):
        step=B/41*2**(-h)
        _,x,y=best
        for i,j in product(range(-1,2),repeat=2):
            X=x+step*i;Y=y+step*j
            best=min(best,(solve(X,Y,k,r)[0][0],X,Y))
    value,x,y=best
    bands,v=solve(x,y,k,r)
    def coefficients(h):
        L=lambda i,j:solve(x+i*h,y+j*h,k,r)[0][0]
        return [(L(1,0)+L(-1,0)-2*value)/(10*h*h),(L(0,1)+L(0,-1)-2*value)/(10*h*h),
            (L(1,1)-L(1,-1)-L(-1,1)+L(-1,-1))/(40*h*h)]
    C=[(4*a-b)/3 for a,b in zip(coefficients(.001),coefficients(.002))]
    return dict(kappa=k,r=r,grid_min=min(grid),low_grid_size=len(low),max_unit_survival_low_grid=max(low),
        trial_q=q0,trial_lambda=ref,minimum_q=[x,y],minimum_lambda=value,bands=bands,
        curvature_x_y_xy=C,W_coefficient=1+k/25,X_Y_survival=post(v,x,y,r),loops=loops(v,x,y,r))
def bounds():
    # Conservative rational majorants for sqrt(h0), with sqrt(5) >= 2.236.
    upper=1
    out=[]
    for root in (1,.693,.436,.347,.317):
        assert root**2>=upper
        m=(2.236-root)**2
        ratio=.5/(m-1)
        upper=.5*ratio
        out.append(dict(H0_upper=upper,m_lower=m,amp_ratio_upper=ratio))
    return dict(iterations=out,leakage_lower=1-((math.sqrt(2)*ratio+ratio**2)/(1+ratio**2))**2)
if __name__=='__main__':
    assert hashlib.sha256(Path('preregister.md').read_bytes()).hexdigest()==Path('preregister.sha256').read_text().split()[0]
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'diag'
        subprocess.run(['c++','-std=c++17','-O3','diag.cpp','-o',str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as solver:
            results=[test(k,r) for k,r in ((0,1),(.25,1),(.25,-1))]
            solver.stdin.close();assert solver.wait()==0
    out=dict(bounds=bounds(),tests=results)
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
    print(out)
