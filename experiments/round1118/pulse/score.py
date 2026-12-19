import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
def read(f):
 t,*v=np.loadtxt(f).T
 z=np.array(v);q=np.fft.fft(z,axis=0)[1]/5
 p=-np.unwrap(np.angle(q))
 assert np.all(np.diff(p)>0) and np.all(t==np.arange(len(t)))
 return p-p[0],z.mean(0),np.sqrt(np.mean((1+z)**2,axis=0)),abs(q)/abs(q[0])
def worst(a):
 lo=0;hi=.1
 t=np.arange(6001)
 for _ in range(45):
  mid=(hi+lo)/2
  if max(np.max(z[1000:]-np.minimum.accumulate(z)[:-1000]) for z in (sg*a[2000:]-mid*t for sg in [-1,1]))>0:lo=mid
  else:hi=mid
 return hi*1e6
def test(prefix,s,A='.001'):
 f=f'{prefix}_{s}_'
 b=read(f+'0.dat')
 p,m,w,r=read(prefix+'.ref')
 assert np.allclose(p[:8001],b[0],rtol=0,atol=1e-10)
 inv=PchipInterpolator(p,np.arange(len(p)),extrapolate=False)
 t=np.arange(8001)
 def integ(x):return cumulative_trapezoid(x,initial=0)
 inc=integ(float(A)*s*np.sqrt(np.pi/2)*(erf((t+10-3500)/(2**.5*s))-erf((t-10-3500)/(2**.5*s)))/20)
 data=[];amp=[]
 for sign in ['','-']:
  q,x,y,z=read(f+sign+A+'.dat')
  d=inv(q)-t
  assert np.isfinite(d).all()
  data.append(np.array([d,integ(x-b[1]),integ(y-b[2])]))
  amp.append(min(z[2000:]))
 d,m,w=(data[0]-data[1])/2
 even=(data[0][0]+data[1][0])/2
 print(prefix,s,A,*[round(z,6) for z in [min(amp),data[0][0][-1],data[1][0][-1],inc[-1],d[-1],d[-1]/inc[-1],worst(inc),worst(d),worst(d-inc),worst(d-inc)/worst(inc),worst(d-m),worst(d-w),worst(even),worst(data[0][0]-inc),worst(data[1][0]+inc)]])
 print('phase response at t=2000,3500,5000,6500,8000',np.round(d[2000::1500],6))
if __name__=='__main__':
 print('config sigma A min_amp final_plus final_minus ideal odd ratio peak_ideal peak_odd residual relative mean_err rms_err even plus_err minus_err')
 for row in open('run.log'):
  h,k,w,s=row.split()
  test('_'.join([h,k,w]),int(s))
 test('1_.1_70',600,'.0001')
