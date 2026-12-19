"""Direct Fourier synthesis on a small cube to check inverse.cc."""
from pathlib import Path
import subprocess,tempfile
from math import cos,pi,exp,fsum,log
def check():
    N=90
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'inverse'
        subprocess.run(['c++','-std=c++17','-O3','inverse.cc','-o',exe],check=True)
        data=subprocess.check_output([exe,str(N)],text=True)
    values={(int(k),int(i)):float(y) for k,i,y in (x.split() for x in data.splitlines())}
    m=N//2+1
    grid=range(m)
    trig=[[cos(2*pi*i*j/N) for i in grid] for j in grid]
    weight=[1 if j in (0,m-1) else 2 for j in grid]
    def rho(i,j,k):
        r=.04*(i*i+j*j+k*k)
        return exp(-r/5.12) if r<=64 else 0.
    # Rotate axes on each application. After three applications each
    # coordinate has been transformed exactly once.
    a=[[[rho(i,j,k) for k in grid] for j in grid] for i in grid]
    for _ in range(3):
        a=[[[sum(r*w*c for r,w,c in zip(row,weight,column)) for row in plane] for plane in a] for column in trig]
    # Order of axes does not matter for this cubic source.
    scale=a[0][0][0]*(.2*N)**3
    spec=[.5*(1-cos(2*pi*j/N))+2*(1-cos(10*pi*j/N)) for j in grid]
    D=.19671567867310397**-2
    x=D-.8+.2*log(84.7944954564049)
    y=D-.8+.2*log(35.20767855)
    for i in grid:
        for j in grid:
            for k in grid:
                u=spec[i]+spec[j]+spec[k]
                v=((u-x+u-y)/2-D)/((u-x)*(u-y)-D*D) if u else 0.
                a[i][j][k]*=v*weight[i]*weight[j]*weight[k]/scale
    errors=[]
    for j in (1,2,3):
        for r in (0,11,17,25,36,41):
            x,y,z=[trig[r if n<j else 0] for n in range(3)]
            s=fsum(a[i][k][l]*x[i]*y[k]*z[l] for i in grid for k in grid for l in grid)
            errors.append(abs(s-values[j,r]))
    print('Maximum absolute field error',max(errors))
    assert max(errors)<1e-10
if __name__=='__main__':check()
