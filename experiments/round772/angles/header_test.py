import numpy as np,subprocess,sys
from pathlib import Path
def read(law):
 raw=subprocess.check_output([sys.executable,'init.py',law,'iso','4','4','2'])
 return np.frombuffer(raw,dtype='i',count=4),raw[16:]
a,x=read('tour');b,y=read('linear');u,_=read('uniform')
assert np.array_equal(a[:3],b[:3]) and x==y
assert (a[3],b[3],u[3])==(0,1,0)
print(a,b,u,'payload identical',len(x))
