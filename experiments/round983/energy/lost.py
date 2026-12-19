from sumrule import *
for tag in ['weak','mixed','pure']:
 E=launchenergy(tag)
 b=np.load(f'../../round931/retarded/{tag}_1.0_0.125.npy')
 for R in [150,200,250]:
  u=np.arange(1081)-R;q=-R*b[:,R];qdot=CubicSpline(u,q)(u,1)
  loss=simpson(qdot**2,x=u)
  print(tag,R,'radiative loss',loss,'fraction',loss/E,'remainder',E-loss)
  for w in [150,300,450,600]:
   print(w,simpson(q*wgt(u,w),x=u)/(E-loss))
