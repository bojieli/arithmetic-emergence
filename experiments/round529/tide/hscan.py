from launch import *
receiver('a')
for h in [1.25,.8,.5]:
    extended.run(220,'b',9,h,.05,prefix='a')
