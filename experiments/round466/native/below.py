from balance import *
from launch import task
start(.5,2400,[.4085],4,'below')
for N in [1,4]:task(('below',.4085,N,1,.05,300,1600))
