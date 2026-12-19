from measure import *
import glob
for name in sorted(glob.glob('dip*_*.npz')):
 style,w,D,v,h,dt,L,T=name.removesuffix('.npz').split('_')
 if style not in ['dip','dipbox','dipmatch']:continue
 r=np.load('_'.join(['rest',w,'0','0',h,dt,L,T])+'.npz');z=np.load(name)
 for key in ['e150','track','e100']:
    t=z['t'];q=t<=2033;t=t[q];x=z[key][q]
    vel=savgol_filter(x,41,3,deriv=1,delta=.5);tau=cumulative_trapezoid(np.sqrt(1-vel*vel),t,initial=0)
    ref=np.unwrap(np.angle(r['Worigin'][q]));P=CubicSpline(t,ref)(tau);age=np.unwrap(np.angle(z['Worigin'][q]))
    d=ref-P;err=age-P
    print(style,w,L,key,*[f'{y:.7g}' for y in [x[-1],max(abs(x[-121:]))/z['width'][0],vel[-1],d[-1],err[-1]/d[-1],np.mean(err[-121:]/d[-121:]),ref[-1]-float(w)*t[-1]]])
