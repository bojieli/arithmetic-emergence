from score import *
def get(u,k):
 a=np.fromfile(f'data/v{u}_{k}').reshape(-1,5)
 return a[:,1]+1j*a[:,2]
def assess(k):
 q=get(0,k);b=raw(0,1)
 for u in [0,.125,.625,1]:
  v=get(u,k);e=raw(u,1)
  actual=p(e)-p(b);dg=p(v)-p(q)
  print(k,u,'end',dg[-1],'error',dg[-1]-actual[-1],'history RMS',rms(dg-actual),'max component err',max(abs(v-e)))
  if k==1:assert max(abs(v-e))<1e-8
for k in [0,1,2]:assess(k)
