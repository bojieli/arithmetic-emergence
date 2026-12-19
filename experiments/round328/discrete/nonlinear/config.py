from choose import *
import sys
labels=['pure','high','spread','neutral','mix5','mix25','velocity','wrong']
settings=[(.01,0,0),(.01,0,1),(.01,1,0),(-.01,1,0),(.1,1,0)]+[(.01,1,x) for x in range(1,8)]
if __name__=='__main__':
 d=int(sys.argv[1]);print(600*d,d)
 for amp,nl,mode in settings:
  for k in tags:print(k,amp,nl,mode)
