from launch import *
receiver('a')
for tag in 'bc':
    for h,M,dt in [(1,9,.05),(2,11,.05),(2,9,.1),(1,11,.05)]:
        extended.run(220,tag,M,h,dt,prefix='a')
