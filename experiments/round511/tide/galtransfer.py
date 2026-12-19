import incident,quad,moving,gal
import numpy as np
for D,w in [(300,'0.394591845'),(220,'0.38798')]:
    d=np.load('../../round488/array/native_'+w+'_4.npz')
    m=slice(480,721)
    A=-np.mean(d['r'][m]*(d['X'][m]-1).mean((1,2)))
    print('D, w, A',D,w,A)
    incident.A=quad.A=moving.A=gal.A=A
    gal.series(D,outer=False)
