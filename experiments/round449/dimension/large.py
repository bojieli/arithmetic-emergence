from axes import *
from scipy.integrate import quad
from scipy.special import roots_legendre
m,w=multiplet()
def exchange(k,n,order,reg):
    if n:
        q,p=spectrum(n)
    elif order==4:
        t,p=roots_legendre(1024)
        q=2*(1-np.cos(np.pi*(t+1)/2))
        p=p/2
    if order==4:q=q+q*q/12
    def heat(t):
        if not n and order==2:return ive(0,2*t)
        return np.exp(-q*t)@p
    def integrand(y):
        t=np.exp(y)
        return np.exp(-(reg+m)*t)@w*(heat(t)-heat(t/k)**k)
    return 2*quad(integrand,-24,np.log(50/reg),epsabs=1e-11,epsrel=1e-11)[0]/(1-1/k)
print('n(0 infinite), order, regulator, penalty crossing from one axis to k=2..8')
for n in [5,13,51,0]:
    for o in [2,4]:
        for reg in [.01,.0001]:
            x=[exchange(k,n,o,reg) for k in range(2,9)]
            print(n,o,reg,*[round(z,8) for z in x])
