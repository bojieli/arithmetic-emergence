from score import *
from scipy.interpolate import CubicSpline,make_interp_spline
for tag,p in periods.items():
 q=np.load(f'finite/{tag}_1.0_2.0_0.125_6080_1.0.npz')
 d=np.load(f'../../round870/drift/{tag}_0.125.npz')
 t=np.arange(8641)
 i=np.arange(540,5800)
 u=i-.37986
 def xyz(x):
  return make_interp_spline(np.arange(6081),x*np.exp(-.4j*np.arange(6081)),k=13)(u)*np.exp(.4j*u)
 direct=d['z'][1,i]
 test=xyz(q['z'])
 # Compare carrier shifts by referencing the same common baseline.
 w=slope(i,d['phase'][0,i]);f=2*np.pi/p
 o=spec(i,d['z'][0,i],d['z'][0,i],w,.3*f)[0]
 print(tag,'field relative RMS',np.linalg.norm(test-direct)/np.linalg.norm(direct),'shift ppm measured vs mapped',*[round((spec(i,v,v,o,.3*f)[0]/o-1)*1e6,6) for v in [direct,test]])
 print('same without remap',round((spec(i,q['z'][i],q['z'][i],o,.3*f)[0]/o-1)*1e6,6))
