from run import *
for v in [(.8,1.2),(1.2,.8),(1.,1.)]:
    for E in [3e-5,1e-4]:
        batch(128,.1,v,E)
    for E in [1e-5,1e-3]:
        batch(128,.1,v,E,4)
