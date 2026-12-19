import numpy as np,math
d=np.array([1,4,6,9,11,14,16])
b=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
rows=[]
for n in range(5,32):
 x,z=np.indices((n,n))
 for r in range(1,n):
    m=n//math.gcd(n,r)
    if m<4:continue
    for phase in [.127,.731]:
        q=np.cos(2*np.pi*r*z/n+phase)
        def M(a,mode):
            out=6*a
            for w,j in zip(b,d):
                offset={'loop':x,'commute':1,'none':0}[mode]*j
                out-=w*(np.roll(a,j,0)+np.roll(a,-j,0)+2*a+a[x,(z+offset)%n]+a[x,(z-offset)%n])
            return out/8
        def measure(q,mode):
            F=q+.5*q*q
            f=M(F,mode)
            return np.mean((1+q)*f),np.mean(F*f)/2
        pred=(1-b[d%m==0].sum())/8
        a,e=measure(q,'loop')
        neg,_=measure(-q,'loop')
        assert max(abs(a-pred),abs(neg-pred),abs(measure(q,'none')[0]))<1e-13
        comm=measure(q,'commute')[0]
        assert abs(comm-(1-b@np.cos(2*np.pi*r*d/n))/8)<1e-13
        # Set full potential energy to E for this initial condition.
        u=2*e-pred
        def equal(E):
            A2=4*E/(pred+np.sqrt(pred**2+8*u*E))
            v,en=measure(q*np.sqrt(A2),'loop')
            assert abs(en-E)<1e-13
            return v/(2*en)
        rows.append([n,r,m,phase,a,pred,comm,e,equal(.0001),equal(.05)])
v=np.array(rows)
np.savetxt('arithmetic.csv',v,delimiter=',',header='n,r,order,phase,measured,prediction,commuting,energy,ratioWeak,ratioFinite')
print(len(v),'max discrepancy',max(abs(v[:,4]-v[:,5])))
for m in sorted(set(v[:,2])):
 w=v[v[:,2]==m]
 print(int(m),*(f'{a:.9g}' for a in [w[0,4],w[:,6].min(),w[:,6].max(),w[:,8].min(),w[:,8].max(),w[:,9].min(),w[:,9].max()]))
