# check that the 15-field (Y, complex psi) sector is closed under the revised-rule force of evolve.cpp,
# and that my analytic forces/potential agree with the 25-component force.
import numpy as np
rng=np.random.default_rng(1)
Tm=np.array([[(i==j)-.8*np.cos(2*np.pi*(i-j)/5) for j in range(5)] for i in range(5)])
def flip(x):
    y=np.zeros(25)
    for i in range(0,25,5): y[i:i+5]=Tm@x[i:i+5]
    return y
def grad(x):
    b=x*(2+x); g=np.zeros(25); e=0; f=np.zeros(25)
    for j in range(25):
        i=j//5;z=j%5
        g[j]=(4*b[j]-b[(j+5)%25]-b[(j+20)%25]-b[5*i+(z+i)%5]-b[5*i+(z+5-i)%5])/8
        e+=b[j]*g[j]/8; f[j]=(1+x[j])*g[j]/2
    return e,f
def grad1(x):
    e0,g=grad(x); y=flip(x); e1,b=grad(y); c=flip(b)
    return .5*(e0+e1),.5*(g+c)
xr=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
def M(k):return (np.diag(4-2*np.cos(2*np.pi*k*xr/5))-U-U.T)/8
B,C,D=M(0),M(2),M(4)
def Vmine(Y,psi):
    s=Y**2+2*abs(psi)**2; w=Y*psi; q=psi**2
    return (s@B@s)/8+np.real(np.conj(w)@C@w)+np.real(np.conj(q)@D@q)/4
def forces(Y,psi):
    s=Y**2+2*abs(psi)**2; w=Y*psi; q=psi**2
    Bs=B@s;Cw=C@w;Dq=D@q
    dY=Y*Bs/2+2*np.real(np.conj(psi)*Cw)
    dpsib=psi*Bs/2+Y*Cw+np.conj(psi)*Dq/2
    return dY,dpsib
Y=1+.3*rng.standard_normal(5); psi=.3*(rng.standard_normal(5)+1j*rng.standard_normal(5))
z=np.arange(5); X=np.zeros(25)
for i in range(5): X[5*i:5*i+5]=Y[i]+2*np.real(psi[i]*np.exp(2j*np.pi*2*z/5))
e,f=grad1(X-1)
print('e/Vmine',e/Vmine(Y,psi))
F=f.reshape(5,5)
for k in range(5):
    print('harmonic',k,np.abs((F*np.exp(-2j*np.pi*k*z/5)).mean(1)).max())
dY,dpb=forces(Y,psi)
print('Y force err',np.abs(F.mean(1)-5*dY/5*1).max(), np.abs(F.mean(1)-dY).max(), np.abs(F.mean(1)-5*dY).max())
fpsi=(F*np.exp(-2j*np.pi*2*z/5)).mean(1)
print('psi ratio',fpsi/dpb)
