from math import log2
import itertools
data={};err=[]
for l in open('data.log'):
 n,w,b,d,t,x,e=map(float,l.split())
 data[n,w,b,d,t]=x;err.append(e)
assert len(data)==len(err)==128
print('N mix both p8 p16 p16fine peakfine ratio16 step_error')
checks=[];diff=[]
for n,w,b in itertools.product([5,7,9,11],[0,.35],[0,1]):
 def f(d,t=.05):return data[n,w,b,d,t]
 p=[log2(f(d,t)/f(2*d,t)) for d,t in [(8,.05),(16,.05),(16,.025)]]
 checks.extend(abs(x-(1 if b else n-2)) for x in p)
 diff.extend(abs(f(d,.025)/f(d)-1) for d in [16,32])
 print(n,w,b,*('%.7f'%x for x in p),'%.6e'%f(32,.025), '%.6f'%2**p[1], '%.5g'%max(diff[-2:]))
print('max exponent error, step sensitivity, direct balance',max(checks),max(diff),max(err))
for b,x in enumerate([1.6786752437574514e-6,.004401163222211226]):assert abs(data[5,0,b,1,.05]/x-1)<1e-10
assert max(checks)<.1 and max(err)<1e-11
