import numpy as np,sys
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,stats,rc,calc,intervals
def run(p):
 r=calc(p+'/rest',70.)
 z=calc(p+'/axial',70.)
 return obs(r,z,.3)
b=run('../../round1128/width/compact')
h=run('../../round1148/space/compact')
t=run('../../round1140/wide/compact')
print('forecast')
pred=obs(h[0]+t[0]-b[0],h[1]+t[1]-b[1],.3)
if '--forecast' in sys.argv:sys.exit(0)
q=run('compact')
for tag,u in zip(['temporal','spatial','forecast error'],[h,t,pred]):
 print(tag);stats(q,u,.3)
print('mixed ages max rms',intervals(q[2]-t[2]-h[2]+b[2],.3))
