from math import gcd
import numpy as np
d=np.array([1,4,6,9,11,14,16])
b=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
out=[]
for n in range(5,32):
    x,z=np.indices((n,n))
    def M(F):
        return (6*F-sum(w*(np.roll(F,j,0)+np.roll(F,-j,0)+2*F+F[x,(z+j*x)%n]+F[x,(z-j*x)%n]) for j,w in zip(d,b)))/8
    for r in range(1,n):
        m=n//gcd(n,r)
        if m<4:continue
        for phase in [.127,.731]:
            t=np.cos(2*np.pi*r*z/n+phase)
            pred=(1-b[d%m==0].sum())/8
            for A in [1,.5,.25,.125,.0625,.03125]:
                X=1+A*t;u=.5*(X*X-1)
                for j,(F,D) in enumerate([(u,X),((X**4-1)/4,X**3),(u+u**3/8,X*(1+3*u*u/8))]):
                    field=(D*M(F)).mean(axis=1)
                    a=field.mean()
                    spec=abs(np.fft.rfft(field))
                    out.append((n,r,m,phase,A,j,a,pred*A*A,np.argmax(spec[1:])+1,min(r,n-r)))
out=np.array(out)
np.savetxt('source.csv',out,header='n r m phase amplitude law mean orig_prediction peak expected',delimiter=',',fmt='%.16g')
for j,name in enumerate(['orig','f4','fstar']):
    print(name,'A n max relative error correct peak, min/max gain, mean abs difference')
    for A in [1,.5,.25,.125,.0625,.03125]:
        y=out[(out[:,4]==A)&(out[:,5]==j)]
        assert len(y)==856
        gain=y[:,6]/y[:,7]
        print(A,len(y),max(abs(gain-1)),sum(y[:,8]==y[:,9]),min(gain),max(gain),np.mean(abs(y[:,6]-y[:,7])))
        if j==0:assert max(abs(gain-1))<1e-9
