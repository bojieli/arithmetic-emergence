import sys
sys.path.insert(0,'../../round1000/time')
from evaluate import run,np
for j,v in [(1,False),(0,False),(2,False),(1,True)]:
    a=run('../../round990/offset',j=j,vol=v)
    b=run('.',j=j,vol=v)
    print('change',b-a,'odd sensitivity',abs((b-a)[0,-2:])>2,'pass',np.max(abs(b[:,-2:]),axis=0)<2)
