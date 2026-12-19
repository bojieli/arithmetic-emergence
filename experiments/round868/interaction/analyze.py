from base import *
from init import data
_,d=data('balanced')
K=1/(1/d).mean(0)
print('stiffness',K.min(),K.max())
assert np.ptp(K)<1e-10
K=K.mean()
def components(m,g):
 p=prefix(m,g)
 a=np.loadtxt(p+'.txt')
 assert abs(a-np.loadtxt(control(m,g))).max()<1e-7
 q=np.load(p+'.npy',mmap_mode='r')
 assert q.shape==(241,6,38,721)
 e,pot,ax,h,y,j=q.transpose(1,0,2,3)
 full=e+pot+ax+h
 old=np.load('../../round'+('859' if m=='.48' else '861')+'/center/'+p+'.npy')
 assert abs(full-old).max()<1e-9
 flux=float(g)*K
 cross=flux*y
 bg=.5*flux*float(g)*2*np.pi*np.where(r==0,.25,r)[:,None]
 return a[:,1],{'full':full,'subtract':full-cross+bg,'omit':full-cross,'no_axial':full-ax,'kinetic':e,'nonneutral_kinetic':e-j,'no_neutral_kinetic':full-j}
def fit(x,w,lo):
 s=slice(lo,241-lo);u=(t[s]-120)/100
 b=np.stack([np.ones_like(u),u,u*u],1)
 h=np.stack([np.cos(200*w*u),np.sin(200*w*u)],1)
 return np.polyfit(u,x[s],1)[0]/100,2*np.linalg.lstsq(np.c_[b,h,h*u[:,None]],x[s],rcond=None)[0][2]/1e4
def process(m):
 gs=['0']+sgn
 a=[components(m,g) for g in gs]
 w=[regress(axis(m,g),40)['w'] for g in gs]
 for R in [55,40,65]:
  for k in a[0][1]:
   pos=[track(q[k],x,R) for x,q in a]
   for lo in windows:
    b=[fit(x,f,lo) for (x,dx),f in zip(pos,w)]
    v=b[0][0];acc=(b[1][1]-b[2][1])/.0006
    print(m,R,k,lo,'v a error lastshift',v,acc,acc/(v*v-U*U)-1,max(y[1] for y in pos),flush=True)
for m in ['.48','.40']:
 try:process(m)
 except FileNotFoundError as e:print('pending',e)
