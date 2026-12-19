from check import *
print('h, single-label peak excess, h*peak, potential, gradient, full-site mean Hessian scaled norm')
for h in 2.**(-np.arange(1,13)):
    g=0
    y=np.ones(N)
    coeff=(3*h/(2*N))*(a[0,g]+a[-1,g])
    y[g]+=1/np.sqrt(coeff)
    z=y*y
    E=h**3*(z@M@z)/(8*N)
    Hess=y[:,None]*M*y[None,:]+np.diag(M@z)/2
    print(h,y[g]-1,h*(y[g]-1),E,coeff*(y[g]-1)**2,h*h*np.max(abs(np.linalg.eigvalsh(Hess))))
