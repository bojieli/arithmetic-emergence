from score import *
q=Path('hi2_.1.raw')
if q.stat().st_size>=1600000:
 a=np.fromfile(q,complex,count=100000).reshape(1000,100)
 print(measure(a,'hi2',.1,3000,10000))
