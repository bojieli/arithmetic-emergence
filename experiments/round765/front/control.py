from finite import *
from scipy.ndimage import gaussian_filter1d
print('q h law D R w peakPeriod accel_nuisance bare gaussian edge8 edge16 gain1 gain2 gain3 velocity deltaV windows')
for q,h,law,D,R,actual,y,f,g,d,r in packages():
 if q=='758' and law=='tour' and h!='.04':continue
 X,Z=basis(D,g)
 for w in [(360 if D==200 else 380,440),(390,440)]:
    a,b=w
    gauss=local(gaussian_filter1d(y,4.5),(a,b-16),0)[2]
    filt=lambda x:np.convolve(x,np.ones(8)/8,'same')
    edge=local(filt(y),(a,b-4),0)[2]
    two=local(filt(filt(y)),(a,b-8),0)[2]
    v=[local(y,w,k)[2] for k in range(4)]
    vchange=(local(y,(b-23,b))[1]-local(y,(a,a+23))[1])/(b-a-23)
    print(q,h,law,D,R,a,fmt(tone(y-X-Z),*([val*1e6 for val in [v[2],v[0],gauss,edge,two,*v[1:],vchange]])))
print('finite difference force check')
for law,h in [('tour','.04'),('tour','.08'),('uniform','.04')]:
 g=env(200,h,law);l=env(240,h,law)
 # average acceleration predicted at midpoint via finite difference across axial stations
 avg=2*c*c*A*(g/200-l/240)/40
 for w in [(200,240),(270,350),(390,440)]:
    z=avg[w[0]:w[1]+1]*1e6
    print(law,h,w,fmt(np.mean(z),np.min(z),np.max(z),2*c*c*A/(200*240)*1e6))
