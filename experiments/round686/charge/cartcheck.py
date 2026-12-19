import numpy as np
for lab in ['10','8','625','5','8b']:
 x=np.loadtxt('h'+lab+'.csv')
 for stride in [1,4]:
    t=x[::stride,0]
    E,S,D,H,P,Q,J,A,U,L,neg,rr,B,Z=x[::stride,9:].T
    avg=lambda z:np.trapezoid(z,t)/80
    end=lambda z:(z[-1]-z[0])/80
    res=avg(S+H-E)+end(D)
    print(lab,stride,'ppm raw, Bdt, endpoint, corrected',*(np.r_[res,avg(B),end(Z),res-avg(B)+end(Z)]/avg(E)*1e6).round(5))
