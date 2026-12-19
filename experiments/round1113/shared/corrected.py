from independent import *
from scipy.integrate import cumulative_trapezoid
f=Path('../../round1109/isolation')
x,y=raw(Path('../../round1103/moving/compact'),'rest')
def scalar(k):
 z=np.loadtxt(f/f'scalar/8_{k}_0.txt')
 return np.interp(y,z[:,0],z[:,1])
x-=np.sqrt((2-2*np.cos(2*np.pi/5))/8)*cumulative_trapezoid(scalar(1)-scalar(0),initial=0)
est=PchipInterpolator(x,y,extrapolate=False)
f=Path(sys.argv[1])
ref='rest' if (f/'rest.npz').exists() else 'fullrest'
inv=PchipInterpolator(*raw(f,ref),extrapolate=False)
for n in [ref,'native','matched','axial']:
 if not (f/(n+'.npz')).exists():continue
 p,t=[a[2000:] for a in raw(f,n)]
 u=est(p)
 assert p[0]>=0 and p[-1]<2*x[-1]-x[-2]
 mask=p>x[-1]
 u[mask]=y[-1]+(p[mask]-x[-1])/(x[-1]-x[-2])
 w=inv(p)
 assert np.isfinite(u+w).all()
 print(n,'extended',sum(mask),'predicted and direct',score(t,u),score(t,w),'max discrepancy',score(t,u-w+t))
