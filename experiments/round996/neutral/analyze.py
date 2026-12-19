from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid as cum
c=.712768189823743
t=np.arange(721)
period=np.arange(480,681)
q=np.array([-16,-8,-4,-2,-1,0,1,2,4,8,16])
def load(r,tag):
 p=Path(str(r)+tag+'.dat')
 if p.exists() and p.stat().st_size==721*13*125*8:return np.fromfile(p).reshape(721,13,125)
def base(x):
 a=t[:,None]
 z=x[None,:]
 u=np.clip(.5+(a[:,:,None]+np.stack([z,-z],axis=2)/c-300)/150,0,1)
 w=u**3*(10+u*(-15+6*u))
 return -.004*(w[:,:,0]-w[:,:,1])
def age(z):return cum(z,t,axis=0,initial=0)
def fit(y):return np.polyfit(t[period],y[period],1)[0]
def scales(z):return [np.sqrt(np.mean(z*z)),np.max(abs(z))]
def evaluate(r,x,name):
 h=.02 if r==985 else .04
 pts=np.r_[q,-h,h]
 b=base(pts)
 field=x.mean(2)
 m=field[:,5]
 a=age(m)
 err=field-b
 center=x[:,5]
 sd=center.std(axis=1)
 amp=center.reshape(721,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 impulse=[]
 for j in [1,2,3,4]:
    s=pts[5+j]
    if j==1:l,k=4,3
    else:l,k=5-j,5-j-1
    slope=-c*(8*(field[:,5+j]-field[:,l])-(field[:,5+j+1]-field[:,k]))/(12*s)
    impulse.append(age(slope)[680])
 impulse+=[age(-c*(field[:,-1]-field[:,-2])/(2*h))[680]]
 print(name,'rate, late mean, A480 A680, peak',*np.round(np.array([fit(a),m[period].mean(),a[480],a[680],abs(m).max()])*1e6,7))
 print('impulse at 680, strides 1 2 4 8 h',*np.round(impulse,10))
 print('center rms across all labels full, late; W2 full, late, peak ppm',*np.round(np.array([np.sqrt(np.mean(sd**2)),np.sqrt(np.mean(sd[period]**2)),np.sqrt(np.mean(abs(amp)**2)),np.sqrt(np.mean(abs(amp[period])**2)),np.max(abs(amp))])*1e6,7))
 print('offset residual age rate ppm at ±16,8,4,2,1 and 0',np.round(fit(age(err[:,:11]))*1e6,6))
def main():
 y=np.repeat(base(np.r_[q,-.04,.04])[:,:,None],125,axis=-1)
 evaluate(969,y,'homogeneous')
 for r in [969,990,985]:
    a=load(r,'lin');b=load(r,'plus');d=load(r,'minus')
    if a is not None:evaluate(r,a,str(r)+' lin')
    if b is not None and d is not None:
        evaluate(r,(b-d)/2,str(r)+' odd')
        evaluate(r,(b+d)/2,str(r)+' even')
if __name__=='__main__':main()
