"""Deterministic Bayesian enumeration and quantum bounds. Python 3.10+, no libraries."""
import math, json
from pathlib import Path

def phase_optimal(m,r):
    weights=[0]*m
    for j in range(r+1):
        weights[j%m]+=math.comb(r,j)
    assert sum(weights)==2**r
    p=[w/2**r for w in weights]
    exact_formula=math.fsum(math.sqrt(v) for v in p)**2/m
    # Independent Fourier POVM normalization and success.
    like=[]
    for h in range(m):
        amp=sum(math.sqrt(v)*complex(math.cos(math.tau*h*j/m),math.sin(math.tau*h*j/m)) for j,v in enumerate(p))
        like.append(abs(amp)**2/m)
    assert abs(math.fsum(like)-1)<1e-10 and abs(like[0]-exact_formula)<1e-10
    assert exact_formula<=min(1,(r+1)/m)+1e-10
    return exact_formula

def binomial(n,p):
    b=[math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    assert abs(math.fsum(b)-1)<1e-11
    return b

def read_xy(m,r,eta=1,copies_per_period=1):
    # Product measurements on independent preparations. All physical counts 0..m*copies_per_period-1.
    # All labels separated by m have identical likelihood. Only enumerate distinct ones.
    xsteps=(r+1)//2; ysteps=r//2
    winners=[0.]*((xsteps+1)*(ysteps+1))
    for k in range(m):
        ang=math.tau*k/m
        bx=binomial(xsteps,(1+eta*math.cos(ang))/2)
        by=binomial(ysteps,(1+eta*math.sin(ang))/2)
        for i,a in enumerate(bx):
            for j,b in enumerate(by):
                ix=i*(ysteps+1)+j
                winners[ix]=max(winners[ix],a*b)
    return math.fsum(winners)/(m*copies_per_period)

def pell():
    rows=[]
    p,q=1,2
    for j in range(6):
        # Avoid cancellation. abs(q(sqrt(2)-1)-p) = 1/(q(sqrt(2)+1)+p)
        d=1/(q*(math.sqrt(2)+1)+p)
        assert abs(2*q*q-(p+q)**2)==1 and abs(d-abs(q*(math.sqrt(2)-1)-p))<1e-11
        overlap=math.cos(math.pi*d)**2
        r=math.ceil(math.log(.19)/math.log(overlap))
        assert overlap**r<=.19<overlap**(r-1)
        rows.append(dict(q=q,p=p,delta=d,one_copy=(1+math.sin(math.pi*d))/2,r95=r))
        p,q=q,p+2*q
    return rows

def main():
    rows=[]
    for m in (4,8,16,32):
        for r in (1,2,4,8,16,32,64,128,256):
            joint=phase_optimal(m,r)
            local=read_xy(m,r)
            noisy=read_xy(m,r,.8)
            alias=read_xy(m,r,1,4)
            assert local<=joint+1e-10 and noisy<=local+1e-10 and abs(alias-local/4)<1e-12
            assert abs(read_xy(m,r,0)-1/m)<1e-10
            if r==1:assert abs(local-2/m)<1e-12 and abs(noisy-1.8/m)<1e-12
            rows.append(dict(M=m,copies=r,ideal_joint=joint,xy=local,xy_80=noisy,xy_four_periods=alias))
            if m==16: print(r,*(round(x,6) for x in [joint,local,noisy,alias]))
    p=pell()
    print(p)
    Path(__file__).with_name('decoder.json').write_text(json.dumps(dict(cyclic=rows,irrational=p),indent=2)+'\n')
if __name__=='__main__':main()
