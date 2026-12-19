from init import *
Q,U=profile()
U-=U.mean((1,2),keepdims=True)
ids,d,chi=data('tour')
print('maximum internal mean in table',abs(U.mean((1,2))).max())
for h in [.08,.04]:
 peak=0
 for i in range(0,97,4):
  z=h*np.arange(-round(97/h),round(97/h)+1)
  r=np.hypot(z,i)
  t=np.clip((96-r)/16,0,1);window=t**3*(10+t*(-15+6*t))
  q=r/(c*.02);j=q.astype(int);f=q-j
  a=((1-f)*U[:,:,:,j]+f*U[:,:,:,j+1]).reshape(2,125,-1)*window
  for sign in [-1,1]:
   for D in [200,240]:
    k=np.rint((z+sign*D/2)/h).astype(int)%len(d)
    v=a+np.gradient(a,axis=-1)*chi[k].T
    peak=np.maximum(peak,abs(v.mean(1)).max(1))
 print(h,'sampled max displacement and velocity means',peak)
