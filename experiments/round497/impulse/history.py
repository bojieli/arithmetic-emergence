import numpy as np,sys,csv
from scipy.integrate import cumulative_trapezoid
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
def score(fname):
 d=np.load(fname+'-traces.npz')
 for k in sorted(d.files):
    style,w,D,v,h,dt,L,T=k.split('_')
    if float(v)==0:continue
    z=d[k];ref=d['_'.join([style,w,'0','0',h,dt,L,T])]
    t=z[0]
    for key,i in ([('track',10),('e150',14),('e100',18)] if style=='ec' else [('track',10)]):
      x=z[i]
      angle=lambda a:np.unwrap(np.angle(a[i+1]+1j*a[i+2]))
      f0=angle(ref);f=angle(z)
      ph=CubicSpline(t,f0)
      u=savgol_filter(x,41,3,delta=.5,deriv=1)
      assert abs(u).max()<1
      tau=cumulative_trapezoid(np.sqrt(1-u*u),t,initial=0)
      a=int(D)*2;b=min(a+1200,len(t)-1)
      for start,end in [(a,b)]+[(s,s+240) for s in range(a,b,240)]:
        keep=slice(start,end+1)
        rate=lambda q:np.polyfit(t[keep],q[keep],1)[0]
        diff=f-ph(tau);diff-=diff[start]
        speed=rate(x)
        pred=ph(tau)[keep]-f0[keep]
        dil=abs(pred[-1]-pred[0])
        yield [style,w,D,v,h,dt,key,(start-a)//2,(end-a)//2,speed,rate(diff)/rate(f0),rate(diff)/-rate(ph(tau)-f0),np.max(abs(diff[keep]))/dil,diff[end]/dil,dil]
wr=csv.writer(sys.stdout)
wr.writerow('style w D v h dt key start end vel err fraction max phase total'.split())
for style in sys.argv[1:]:
 for row in score(style):wr.writerow(row)
