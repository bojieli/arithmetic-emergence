from moving import *
for D in [220,260]:
    for h,dt in [(2,.05),(1,.05)]:
        test(D,h,dt,1200,run_moving,2,True,2,True)
