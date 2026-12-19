from run974 import *
H=c*c;A=b.mean()
F=H/b-1
# Sharp lower estimate on harmonic to total discrepancy via independent curl
flips=np.array([((b-b[p])**2).mean() for p in idx])
print('mean,H,lower,upper,D² steps',A,H,np.sqrt(H+b.min()*np.mean(F**2)/4),np.sqrt(A-flips.min()/(8*b.max())),flips)
print('universal rare-patch lower',np.sqrt(A))
print('estimated mismatch',np.sqrt(A)/.8413087133-1)
for n in [16,32,64,128]:
 print(n,'coherent upper log10',-2*(n-1)*np.log10(125))
# Tangential speed for 2D layered patch, low frequency sinusoid coordinate t=(x-y)/sqrt2.
j=np.arange(2400)
tab=T[w[j+2000]]
L=np.cumsum(tab-A,axis=0)
L-=.5*(L.max(0)+L.min(0))
print('largest L',abs(L).max())
print('h,max corrected edge mismatch, RMS mismatch, max velocity flux residual; dimensionless wave angle/step h/sqrt2')
for h in 2.**(-np.arange(3,13)):
    # neutral wave exp(i(x-y)/sqrt2-i*sqrt(A)*time)
    # p=(∂x−∂y)/2=i/sqrt(2)*u, g=(∂x+∂y)/2=0
    p=1j/np.sqrt(2);theta=h/np.sqrt(2)
    u=np.exp(1j*theta)
    # flux = A(p,−p)+ divergence-free stream pair from h Lp
    f1=A*p+p*(L[1:]-L[:-1]*u)
    f2=-A*p-p*(L[1:]-L[:-1]/u)
    d1=f1/np.sqrt(tab[1:])-np.sqrt(tab[1:])*(u-1)/h
    d2=f2/np.sqrt(tab[1:])-np.sqrt(tab[1:])*(1/u-1)/h
    div=((f1[1:]-f1[:-1]/u)+(f2[1:]-f2[:-1]*u))/h
    print(h,np.max(abs(d1)),np.sqrt(np.mean(abs(d1)**2+abs(d2)**2)),np.max(abs(div+A)))
