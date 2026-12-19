from profile_test import *
from mixed import solve
q=sys.argv[1]
r,A,w=load(q)
rr=np.arange(.125,500,.25)
a=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([A[:3][::-1],A]))(rr)
a=solve(a,rr,w,.25,4)
assert a is not None
z=terms(rr,a,w,1)
print(q,'fine E I Q tailQ Etail J T G U',*z)
print(q,'fine ppm Q/E I/E Q/I',1e6*(z[2]/z[0]-1),1e6*(z[1]/z[0]-1),1e6*(z[2]/z[1]-1))
