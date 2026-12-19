from score import *
from forecast import estimate,timing,Z,g,P
for tag in ('zero','common','weak','untapered','taperonly'):
 a,_=load(tag)
 c,k,h=estimate(a,2000,20000)
 t=timing(c)[0][-1]
 print(tag,'primary component amplitudes',c[0],c[-1],'cosines',k[0],k[-1])
 for exclude in ([],[0],[4],[0,4]):
    ct=c.copy()
    ct[exclude]=0.
    tt=timing(ct)[0][-1]
    print('omit',exclude,'timeM',tt)
 for m in (2e4,1e6,5e6,10e6,20e6,30e6):
    z=abs(c)**2*P*np.expm1(2*g*m)/(2*g*11.1054)
    print('loss',m,'fraction',z.sum(),'first',z[0]/z.sum(),'last',z[-1]/z.sum())
