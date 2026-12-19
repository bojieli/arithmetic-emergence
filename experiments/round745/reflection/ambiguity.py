from fit import *
for k in (1,2):
 def data(tag):
    return Fit(np.fromfile(f'../../round741/boost/0_{k}_{tag}_.002.dat').reshape(81,1000,3))
 f=data('boost');r=data('rest')
 x,u,b=f.solve()[:3]
 rest=r.ray(*r.solve()[:2]);move=f.ray(x,u)
 p=phase(rest);q=phase(move)
 tr=np.linspace(0,t[-1],8193)
 ps=make_interp_spline(t,p,k=9)(tr)
 S=make_interp_spline(t,rest[:,2],k=9)
 print('species',k,'alternative rest clock alignments from [16,64]')
 for off in [-2*np.pi,-.25,0,.25,2*np.pi]:
    idx=np.arange(16,65)
    m=q[idx]+off
    if min(m)<ps[0] or max(m)>ps[-1]:
        print(off,'out of range')
        continue
    age=np.interp(m,ps,tr)
    print('offset',off,'rate',(age[-1]-age[0])/(48*dt),'scalar max discrepancy',max(abs(S(age)-move[idx,2])))
 # Pure complex plane wave. Every center satisfies the same shear.
 for slope in [-.2,0,.4,.8]:
    T1=t[T,None];X1=1.7+slope*T1
    omega=.41;wavenumber=.28;stretch=wavenumber/omega
    residual=np.exp(1j*(omega*(T1+D*stretch)-wavenumber*(X1+D)))-np.exp(1j*(omega*(T1-D*stretch)-wavenumber*(X1-D)))
    print('plane slope',slope,'max reflection error',abs(residual).max())
