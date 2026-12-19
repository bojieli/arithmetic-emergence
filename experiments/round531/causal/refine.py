from batch import *
for l in ['lo','hi','eq']:
    for E in [1e-5,.001]:
        for L,h,dt in [(256,2,.05),(256,1,.05),(512,2,.1)]:run(l,E,L=L,h=h,dt=dt)
