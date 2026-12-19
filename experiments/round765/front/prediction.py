from read import *
print('D tau from arrival t440 t720 F+G vel at720 accel per 1e6 point frontOnlyDisplacement dispersed v t440 one')
for D in [200,240]:
 tf=np.arange(721)
 f=np.r_[env(D,'.04'),np.ones(280)]
 F=cumulative_trapezoid(f,tf,initial=0)
 G=cumulative_trapezoid(F,tf,initial=0)
 a=2*c*c*A/D**2
 y=a*(D/c*F+G)
 v=a*(D/c*f+F)
 lag=tf[-1]-F[-1]
 print(D,lag,y[440],y[720],v[-1],a*1e6,a*D/c*F[-1],v[440])
