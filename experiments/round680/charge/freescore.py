import numpy as np
for withdrag,nodrag in [('fine','free'),('outward','freeout')]:
 d,e=[np.genfromtxt(p+'.txt',names=True) for p in (withdrag,nodrag)]
 d=d[:len(e)];assert np.array_equal(d["t"],e["t"])
 for radius in [60,120,180]:
    for left,right in [(0,600),(680,1500),(1000,1500)]:
        m=(d['t']>=left)&(d['t']<right)&(d['R']==radius)
        print(withdrag,radius,left,right,'drag minus open mean differences A Q S E, rms A',*[round((d[k][m]-e[k][m]).mean(),6) for k in 'AQSE'],round(np.sqrt(np.mean((d['A'][m]-e['A'][m])**2)),6))
