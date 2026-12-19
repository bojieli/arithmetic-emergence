"""Write exact CPU inputs for one ordinary, stationary Gaussian collision experiment."""
import sys,math,re
from math import tau,sqrt
from pathlib import Path
from eig import harper
def basis(c):
    m=c['M'];h=c['h'];L=c['period']
    chi=[1]+[(sqrt(5)-1)/4]*4;norm=sum(v*v for v in chi)
    out=[]
    for i in range(-m,m+1):
        kx=tau*i/L*h
        for j in range(-m,m+1):
            ky=tau*j/L*h;roots,cell=harper(-2,ky,kx)
            for z,v in zip(roots,cell):
                a=sum(x.conjugate()*y for x,y in zip(v,chi))
                vec=[q for y in v for q in ((a*y).real,(a*y).imag)]
                out.append(' '.join(map(str,[z,abs(a)**2/norm,*vec])))
    return '\n'.join(out)+'\n'
def generate(d,L,g,A,sgn):
    h=.2*(1/d);M=L//5
    r=1+.04*(.2*math.log(84.79318771573914)-.8)
    c2=((1+1/r)/2)**2*(1+r*r)/2*(1+.20890894205034952)
    # Legacy common I/O slots k, slope, motion, origin are all zero.
    header=[d,L,M,0.,g,round(22/h),round(.1/h),.4,.20,.90,.90,c2,0.,0.,0.,0.,.30,.65]
    step=tau/L
    radial=[math.exp(-.5*(step/.45)**2*(i*i+j)) if i*i+j<=M*M else 0. for i in range(-M,M+1)for j in range(M*M+1)]
    norm=math.fsum(radial[z*(M*M+1)+i*i+j*j]for z in range(2*M+1)for i in range(-M,M+1)for j in range(-M,M+1)if i*i+j*j<=M*M)
    return header+[.4*x/norm for x in radial]+[A,sgn],basis(dict(M=M,h=h,period=L))
def parse(n):
    d,L,g,A,sign,typ=re.fullmatch(r'd(\d+)L(\d+)g(\d+)a(\d+)(p|n)([12]?)',n).groups()
    s=1 if sign=='p'else -1
    return int(d),int(L),int(g)/1000,int(A)/100*(s if typ else 1),int(typ)if typ else s
if __name__=='__main__':
    n=sys.argv[1];folder=Path(sys.argv[2]);folder.mkdir(exist_ok=False)
    values,cell=generate(*parse(n))
    (folder/'cell.txt').write_text(cell)
    (folder/'launch.txt').write_text(' '.join(map(str,values))+'\n')
