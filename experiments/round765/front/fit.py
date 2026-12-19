from read import *
def local(y,interval,mode=2):
 a,b=interval
 j=(a+b)/2;w=(b-a)/2
 x=(t-j)/w
 mask=abs(x)<=1
 C=[np.ones(len(x)),x,x*x]
 if mode:
    C.extend([x**k*g for k in range(mode+1)for g in [np.cos(.814*t),np.sin(.814*t)]])
 U=np.column_stack(C)[mask]
 coef=np.linalg.lstsq(U,y[mask],rcond=None)[0]
 err=y[mask]-U@coef
 return np.array([coef[0],coef[1]/w,coef[2]*2/w**2,np.mean(err**2)**.5])
def packages():
 for q,h,law in [('759','.04','tour'),('759','.08','tour'),('758','.04','tour'),('758','.04','uniform'),('760','.08','tour')]:
    for D in [200,240]:
       try:z,d,f,r=get(q,D,h,law)
       except FileNotFoundError:continue
       g=env(D,h,law)
       actual=h
       if g is None:g=env(D,'.08');actual='.08'
       for k,R in enumerate([28,36,42]):
          yield (q,h,law,D,R,actual,z[:,k],f,g,d[:,k],r[:,k])
def windows(D):
 tau=round(D/c)
 return [(tau-160,tau-100),(tau-40,tau+40),(tau+50,440),(390,440),(360 if D==200 else 380,440)]
def fmt(*x):return ' '.join('%.7g'%a for a in x)
if __name__=='__main__':
 print('q h law D R emptyh start end velocity(milli) predicted front persistent acceleration(micro) predicted front persistent fitResidual rawAccel driftV')
 for q,h,law,D,R,actual,y,f,g,d,r in packages():
    X,Z=basis(D,g)
    for w in windows(D):
      z,v,a,e=local(y,w)
      _,vx,ax,_=local(X,w)
      _,vz,az,_=local(Z,w)
      print(q,h,law,D,R,actual,*w,fmt(v*1e3,(vx+vz)*1e3,vx*1e3,vz*1e3,a*1e6,(ax+az)*1e6,ax*1e6,az*1e6,e,local(y,w,0)[2]*1e6,local(d,w)[1]*1e3))
