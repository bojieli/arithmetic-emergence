from single import *
for D in [220,260,300]:
    for tag in 'dac':predict(D,tag,M=6,odd=True)
for tag in 'ad':predict(220,tag,M=7,odd=True,dip=True)
