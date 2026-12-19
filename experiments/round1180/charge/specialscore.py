import numpy as np
a=np.loadtxt('special.log',skiprows=1)
print('max residual, min q, stiffness lower bound, max s',max(a[:,9]),min(a[:,10]),min(a[:,11]),max(a[:,12]))
print('mode width both plain_peak corrected_peak ratio internal spatial powers_plain corrected spatial step_rel')
for j in [0,1]:
 for w in [.5,4]:
  for both in [0,1]:
   b=a[(a[:,0]==j)&(a[:,1]==w)&(a[:,2]==both)]
   c=b[(b[:,3]==1)&(b[:,5]==.025)]
   d=b[(b[:,3]==0)&(b[:,5]==.025)]
   z=b[(b[:,3]==1)&(b[:,5]==.0125)]
   p=np.log2([d[-2,6]/d[-1,6],c[-2,6]/c[-1,6],c[-2,8]/c[-1,8]])
   print('XZ'[j],w,both,*[f'{x:.7g}' for x in [d[0,6],c[0,6],c[0,6]/d[0,6],c[0,7],c[0,8],*p,abs(z[0,6]/c[0,6]-1)if len(z)else 0]])
