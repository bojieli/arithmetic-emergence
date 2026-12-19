from batch import *
for l in settings:
    for L in [512,256]:
        run(l,.001,L=L,neutral=False)
    run(l,.0001,L=512)
