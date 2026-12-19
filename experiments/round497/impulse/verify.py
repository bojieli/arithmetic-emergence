from pathlib import Path
import numpy as np,csv
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
def rows(style):
    d=np.load(style+'-traces.npz')
    print('traces',style,len(d.files))
    worst=0;smooth=0;diff=0;diffr=0
    for name in d.files:
        _,w,D,v,h,dt,L,T=name.split('_')
        if float(v)==0:continue
        b=d[name];r=d['_'.join([style,w,'0','0',h,dt,L,T])];t=b[0]
        for i in [2,6]+([10] if len(b)>10 else []):
            x=b[i]
            phase=lambda y:np.unwrap(np.angle(y[i+1]+1j*y[i+2]))
            f=phase(b);g=phase(r)
            sel=(t>=float(D))&(t<=float(D)+120)
            vel=np.polyfit(t[sel],x[sel],1)[0]
            if i!=10:continue
            eg=[]
            for k in (21,41,81):
                u=savgol_filter(x,k,3,deriv=1,delta=.5)
                tau=cumulative_trapezoid(np.sqrt(1-u*u),t,initial=0)
                dtau=f-CubicSpline(t,g)(tau)
                eg.append(np.polyfit(t[sel],dtau[sel],1)[0]/np.polyfit(t[sel],g[sel],1)[0])
            eta=(1-np.sqrt(1-vel**2))
            worst=max(worst,np.ptp(eg)/eta)
            if float(D)>0:smooth=max(smooth,np.ptp(eg)/eta)
            tr=np.array([float(q['err']) for q in csv.DictReader(open(style+'.csv')) if q['key']=='track' and q['w']==w and q['h']==h and q['dt']==dt and q['v']==v and q['D']==D and q['start']=='0' and q['end']=='120'])
            if len(tr):diff=max(diff,abs(tr[0]-eg[1]))
            if style=='mom':
                db=np.load('base-traces.npz')[name.replace('mom','base')]
                diffr=max(diffr,np.max(abs(db-b[:10])))
    print('worst smoothing sensitivity as fraction of slowdown',worst,'smooth only',smooth,'replay diff',diff,'detector replay difference',diffr)
if __name__=='__main__':
    import sys
    for style in sys.argv[1:]:rows(style)
