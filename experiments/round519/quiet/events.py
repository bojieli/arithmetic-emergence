from measure import *
import glob
for name in sorted(glob.glob('dip*_*.npz')+glob.glob('all*_*.npz')):
 if name.startswith('dipbox') or '6325' in name:continue
 style,w,D,v,h,dt,L,T=name.removesuffix('.npz').split('_')
 r=np.load('_'.join(['rest',w,'0','0',h,dt,L,T])+'.npz');z=np.load(name);t=z['t']
 x=z['e150'];vel=savgol_filter(x,41,3,deriv=1,delta=.5);tau=cumulative_trapezoid(np.sqrt(1-vel*vel),t,initial=0)
 ref=np.unwrap(np.angle(r['Worigin']));P=CubicSpline(t,ref)(tau);age=np.unwrap(np.angle(z['We150']))
 S=700 if style.startswith('dip') else 2100
 d=int(T)-2100-2*S
 print(name,'T x velocity lag err(mrad) amp(%) width(%) E-1(ppm)')
 for a in [d,S,d+S,2*S,d+2*S,d+2*S+120,int(T)]:
    i=a*2
    print(a,*(round(q,6) for q in [x[i],vel[i],ref[i]-P[i],1000*(age[i]-P[i]),100*(abs(z['We150'][i]/r['Worigin'][i])-1),100*(z['width'][i]/r['width'][i]-1),1e6*(z['mom'][i,6]/r['mom'][i,6]-1)]))
