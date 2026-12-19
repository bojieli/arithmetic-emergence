"""Dimensionless source-free Maxwell echo. Python standard library, radians."""
import math as M, json, csv
from pathlib import Path
from functools import lru_cache
from collections import Counter
pi=M.pi
# distances expressed as multiples of pi/30
spaces={'S3':{0:1},'RP3':{0:1,30:1},
        'Poincare':{0:1,6:12,10:20,12:12,15:30,18:12,20:20,24:12,30:1},
        'Prism':{i:1 if i in (0,30) else 62 if i==15 else 2 for i in range(31)}}
def scale(L,m):return 12+3*m*L*L
def jet(x,L,m):
    x=M.remainder(x,2*pi)
    if abs(x)>=pi/L:return (0.,)*4
    a=L/2; n=2*m; c=M.cos(a*x);s=M.sin(a*x)
    h=c**n; h1=-n*a*c**(n-1)*s
    h2=n*a*a*((n-1)*c**(n-2)*s*s-c**n)
    h3=n*a**3*((3*n-2)*c**(n-1)*s-(n-1)*(n-2)*c**(n-3)*s**3)
    u=M.sin(x);v=M.cos(x)
    return h*u,h1*u+h*v,(h2-h)*u+2*h1*v,(h3-3*h1)*u+(3*h2-h)*v
@lru_cache(None)
def coeff(m):
    return [(j,M.comb(2*m,m+j)*(2 if j else 1)/4**m) for j in range(m+1)]
def primitive(x,L,m):
    x=M.remainder(x,2*pi)
    if abs(x)>=pi/L:return 0.
    return M.fsum(w*(M.cos(r*pi/L)-M.cos(r*x))/(2*r)
        for j,w in coeff(m) for r in (1-j*L,1+j*L))
def path(i,t,L,m,mag=False):
    a=pi*i/30
    if i in (0,30): J,A,B,C=[v if i==0 else -v for v in jet(t+a,L,m)]
    else:
        if min(abs(M.remainder(a+t,2*pi)),abs(M.remainder(a-t,2*pi)))>=pi/L:return 0.
        v=2*M.sin(a); x=jet(a+t,L,m);y=jet(a-t,L,m)
        J=(primitive(a+t,L,m)-primitive(a-t,L,m))/v
        A=(x[0]+y[0])/v;B=(x[1]-y[1])/v;C=(x[2]+y[2])/v
    P,Q=2*(5*A-C),2*(2*J-4*B)
    return ((P*M.sin(t)+Q*M.cos(t)) if mag else (P*M.cos(t)-Q*M.sin(t)))/scale(L,m)
def time_space(g,t,L=80,m=6,mag=False):
    return sum(n*path(i,t,L,m,mag) for i,n in spaces[g].items())
def integral(j,L,m):
    if j%L==0:
        k=j//L
        return M.comb(2*m,m+k)/4**m if k<=m else 0
    b=j/L
    return M.comb(2*m,m)/4**m*M.sin(pi*b)/(pi*b)*M.prod(k*k/(k*k-b*b) for k in range(1,m+1))
def mult(g,k):
    total=0
    for i,n in spaces[g].items():
        a=pi*i/30
        total+=n*(k if i==0 else k*(-1)**(k-1) if i==30 else M.sin((k*i%60)*pi/30)/M.sin(a))
    size=sum(spaces[g].values())
    assert abs(total-size*round(total/size))<1e-7
    return round(total/size)
def modes(g,K,L=80,m=6,mag=False):
    size=sum(spaces[g].values());b=[0.]*(K+2)
    for k in range(1,K+1):
        w=(integral(k-1,L,m)-integral(k+1,L,m))/L
        w*=size*mult(g,k)/(k*scale(L,m))
        b[k-1]+=(-1 if mag else 1)*w*(k-1)**2*(k-2)
        b[k+1]+=w*(k+1)**2*(k+2)
    return [(i,z) for i,z in enumerate(b) if z]
def spec(b,t,mag=False):return M.fsum(z*(M.sin(i*t) if mag else M.cos(i*t)) for i,z in b)
def main():
    out={}
    for g in spaces:
        data={};out[g]=data
        data['order']=sum(spaces[g].values())
        data['first_modes']=[k-1 for k in range(2,62) if mult(g,k)]
        for L in (80,100,120):
            u=next((i/30 for i in spaces[g] if i),2.)
            grid=[u+j/L/1000 for j in range(-1000,1001)]
            peak=max(grid,key=lambda s:abs(time_space(g,s*pi,L)))
            data[L]=dict(center=u,peak=peak,value=time_space(g,peak*pi,L),at_center=time_space(g,u*pi,L))
        data['T']=time_space(g,pi)
        data['2T']=time_space(g,2*pi)
        assert abs(data['2T']-1)<1e-12 and abs(data['T']-(g!='S3'))<1e-12
        times=sorted({0.,pi,2*pi,.173*pi,*[pi*(i/30+j/80) for i in range(31) for j in (0,.19,.68,1.08)]})
        data['max_abs_diff']={}
        for k in (512,1024,2048,4096,8192):
            b=modes(g,k)
            data['max_abs_diff'][k]=max(abs(spec(b,t)-time_space(g,t)) for t in times)
        assert data['max_abs_diff'][8192]<1e-7
        b=modes(g,8192,mag=True)
        data['magnetic_error']=max(abs(spec(b,t,True)-time_space(g,t,mag=True)) for t in times)
        assert data['magnetic_error']<1e-7
        data['half_peaks']=[max(abs(time_space(g,pi*(.5+j/80000),mag=mag)) for j in range(-1000,1001)) for mag in [False,True]]
        print(g,data[80],data['max_abs_diff'])
    assert all(mult('Poincare',k+1)==sum(1 for a in range(k//12+1) for b in range(k//20+1) if k-12*a-20*b in (0,30)) for k in range(241))
    out['check_times']=len(times)
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
    with open('traces.csv','w') as f:
        w=csv.writer(f);w.writerow(['t_over_T',*spaces,*['B_'+g for g in spaces]])
        for i in range(24001):
            t=i/12000;w.writerow([t,*[f'{time_space(g,t*pi,mag=mag):.12g}' for mag in [False,True] for g in spaces]])
if __name__=='__main__':main()
