from batch import *
from hold import pairs,key
R,N,M,T,a,h,_=pairs[-1]
last=Path(key(R,M,a,h)+'.json')
def seconds_left():
 return datetime.datetime(2026,12,14,6,23,tzinfo=datetime.timezone.utc).timestamp()-time.time()
while not last.exists() and seconds_left()>220:time.sleep(4)
if last.exists() and seconds_left()>220:
 run([job('longboth20',20,280,12400,exe='combined')])
else:print('Insufficient remaining slot for a complete R20 combined launch.')
