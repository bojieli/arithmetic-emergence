from modes import *
coeff=np.loadtxt('coefficients.txt')
for r,h,vs,vm,vi,_ in coeff:
 if not h:continue
 for k in ('fixed','neutral','coherent','separate'):
    B=dict(fixed=c*c,neutral=vs,coherent=vm,separate=vi)[k]
    print('round',r,h,k,'u',np.sqrt(B),'a/aOrig',B/c**2,'a/a769',B/coeff[(coeff[:,0]==769)&(coeff[:,1]==h),dict(fixed=2,neutral=2,coherent=3,separate=4)[k]][0] if k!='fixed' else 1,'boost .5c',np.sqrt(1-.25*c*c/B),'same tilt v/c',.5*B/c**2)
