from inertial import *
for D,tag in [(220,'a'),(300,'d')]:
    for dt in [.025,.1]:run(D,tag,9,2,dt)
