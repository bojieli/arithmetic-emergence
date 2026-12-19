import numpy as np
D=np.genfromtxt('results.txt',dtype=None,names=True,encoding=None)
names=['Ac0.9','A1.0','A1.1','B0.9','B1.0','B1.1']
def get(name,w,h=1,dt=.0625,r=120):
 a=D[(D['name']==name)&(D['width']==w)&(D['h']==h)&(D['dt']==dt)&(D['R']==r)]
 assert len(a)==1
 return a[0]
def rows(*args):return np.array([get(n,*args) for n in names])
c=np.array([.9,1.,1.1]*2)
for r in [120,160]:
 a=rows(50,1,.0625,r)
 b=rows(-1,1,.0625,r)
 print('R',r,'pred, shape slope, impulse/initial impulse response, late momentum ratio, speed inferred from slope and tilt')
 print(np.stack([a['alpha'],a['shapeSlope'],a['impulse']/b['P0'],a['P820']/b['P820'],np.sqrt(a['shapeSlope']/a['tilt'])]).T)
 print('control translation error',max(abs(b['shapeSlope']-1)),'tilt error',max(abs(b['tilt']-1/c**2)))
 print('momentum ratio error',max(abs(a['P820']/b['P820']-a['alpha'])))
for a in [rows(50),rows(100),rows(50,1,.03125),rows(50,.5,.03125)]:
 print('width,h,dt',a[0]['width'],a[0]['h'],a[0]['dt'])
 for col in ['alpha','cenSlope','shapeSlope','tilt']:
    y=a[col]
    print(col,'A-B',y[:3]-y[3:])
    if col=='shapeSlope':
        print('demeaned',np.diff((y[:3]-y[3:])),'RMS errors full/square/unit',*[np.sqrt(np.mean((y-u)**2)) for u in [a['alpha'],c**2,1]])
        print('maxerr',max(abs(y-a['alpha'])),max(abs(a['cenSlope']-a['alpha'])),max(abs(a['tilt']-a['alpha']/c**2)))
for first,second in [(rows(50),rows(50,1,.03125)),(rows(50,1,.03125),rows(50,.5,.03125)),(rows(50),rows(100)),(rows(50),rows(50,1,.0625,160))]:
 print('delta mesh/time/duration/radius',*[max(abs(first[col]-second[col])) for col in ['shapeSlope','cenSlope','tilt']])
