from power import *
a,b,c,d=[np.loadtxt(f,skiprows=1) for f in ['d200_.25','d200_.125','d400_.125','d400_.0625']]
print('omega  Power  rel_step_change rel_box_change  born/vacFD  Wronskian_error')
for A,B_,C_,D_ in zip(a,b,c,d):
    print('%.9f %.6g %.4g %.4g %.7f %.3g'%(D_[2],D_[8],C_[8]/D_[8]-1,B_[8]/C_[8]-1,D_[6]/D_[7],D_[9]))
u,v,t=[np.loadtxt(f) for f in ['w800_.125','w800_.0625','w1600_.125']]
def asymptotic(q):
    w=q[:,2]
    xi=np.sqrt(4*w*w-mu[3])/np.sqrt(m*m-w*w)
    slope=np.diff(np.log(q[:,8]))/np.diff(xi)
    print('ω k/κ log(P) slope-to-next')
    print(np.c_[w,xi,np.log(q[:,8]),np.r_[slope,np.nan]])
asymptotic(t[-7:])
print('Outer convergence on strong branch, overwrites compact domain values')
for a,b in zip(np.loadtxt('s800_.125'),np.loadtxt('s1600_.125')):
    print(a[2],a[8],b[8],a[8]/b[8]-1)
print('Outer convergence on weak branch')
for a,b,c in zip(u,v,t):
    print(a[2],a[8],b[8],c[8],a[8]/c[8]-1)
assert np.allclose(np.loadtxt('e2400_.25')[-3:,8],t[5:8,8],rtol=.03,atol=0)
