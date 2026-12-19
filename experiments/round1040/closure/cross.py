from motion import *
from scalar import field,path
a,b=[vals(record(1006,s)-record(998,'rest')) for s in ['plus','minus']]
print('R998 unscreened minus forecast based on R1006')
def diff(n,s):
    f={998:'996/neutral',1006:'1003/screen',1018:'1011/project'}[n]
    return np.fromfile('../../round'+f+'/998'+s+'.dat').reshape(961,13,125).mean(2)
for d in [2,4,8]:
    for n in [998,1018]:
        for s,x in zip(['plus','minus'],[a,b]):
            du=path(diff(n,s),d)[:3]-path(diff(1006,s),d)[:3]
            print(d,n,s,'change',du,'forecast',x+du)
