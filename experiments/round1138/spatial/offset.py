import numpy as np,csv
from scipy.interpolate import PchipInterpolator
from driver import s,t,v,i,j,phase,scan,sys
m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
results=[]
for prefix in sys.argv[1:]:
 zr,zb=(np.load('offsets/'+prefix+tag+'.npz')['q'] for tag in ['rest','axial'])
 d=np.load(prefix+'-driver.npz')
 a,b=(np.load('slices/'+prefix+tag+'.npz')['out'][np.array([i,j])-2000] for tag in ['rest','axial'])
 D=d['symD'][np.array([i,j])-2000]
 for R in [1,2,4]:
  curv=-np.angle(a[:,64+R]*a[:,64-R]/a[:,64]**2)/R**2
  print(prefix,'curv',R,curv,'quadratic',.5*curv*D*D,'prediction',d['sympred'][np.array([i,j])-2000])
 for k,z in enumerate(range(-8,9)):
  pr=phase(zr[k]);pb=phase(zb[k]);inv=PchipInterpolator(pr,t,extrapolate=False)
  assert max(abs(np.diff(pr)))<np.pi and max(abs(np.diff(pb)))<np.pi
  minamp=min(min(abs(x[2000:]))/abs(x[0]) for x in (zr[k],zb[k]))
  initial=np.angle(zb[k,0]/zr[k,0])
  assert abs(initial-m*v*z)<2e-8
  delta=-np.angle(b[:,64+z]/a[:,64+z])
  for mode in ['aligned','zeroed']:
   q=pb-(m*v*z if mode=='aligned' else 0)
   age=inv(q)
   assert np.isfinite(age[2000:]).all()
   def ppm(i,j):return 1e6*((age[j]-age[i])/((j-i)*s)-1)
   M=scan(age,t*s,1000)
   target=ppm(i,j)
   row=dict(grid=prefix,Z=z,usable=int(minamp>.05 and min(np.diff(pb))>0),minstep=min(np.diff(pb)),mode=mode,minamp=minamp,whole=ppm(2000,8000),target=target,startphase=delta[0],endphase=delta[1],**M)
   results.append(row)
   if mode=='aligned':print(z,'amp, whole, orig, worst, first phase, last phase, failures',*[round(float(row[y]),5) for y in ('minamp','whole','target','worst','startphase','endphase','bad')])
with open('offset.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=results[0]);w.writeheader();w.writerows(results)
