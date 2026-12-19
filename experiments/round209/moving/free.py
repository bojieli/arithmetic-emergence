from design import *
from eig import harper
from tempfile import TemporaryDirectory
import time,subprocess,sys
def bands(c):
    m=c['M'];h=c['h'];L=c['period']
    chi=[1]+[(sqrt(5)-1)/4]*4;norm=sum(v*v for v in chi)
    out=[]
    for i in range(-m,m+1):
        kx=tau*i/L*h;ax=fsum(cos(kx*j) for j in range(-2,3))/5
        for j in range(-m,m+1):
            ky=tau*j/L*h;roots,basis=harper(-2,ky,kx)
            for z,v in zip(roots,basis):
                a=sum(x.conjugate()*y for x,y in zip(v,chi))
                f=a*ax*sum(v[b]*chi[b]*exp(1j*ky*b) for b in range(-2,3))/norm
                out.append(f'{z} {f.real} {f.imag} {abs(a)**2/norm}')
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        exe=tmp+'/free'
        subprocess.run(['c++','-std=c++17','-O3','free.cpp','-o',exe],check=True)
        for j in map(int,sys.argv[1:]):
            z=jobs(j);start=time.monotonic()
            B0=bands(next(iter(z.values())))
            for k,c in z.items():
                if c['gamma']:continue
                text=' '.join(map(str,sequence(c)))+'\n'+B0
                out=subprocess.check_output([exe],input=text,text=True)
                Path(f'{k}.spec').write_text(out)
                print(k,round(time.monotonic()-start,2),out.splitlines()[min(75,c['steps']//c['spacing'])][:100],flush=True)
