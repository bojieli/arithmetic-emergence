from boost import *
def tangent(X,dt,h,ids):
 r=np.arange(h,200+.5*h,h)
 t=len(X)//2
 def grad(x):
    return (8*(x[2:len(r)+2]-x[:len(r)])+np.concatenate([-x[1:2],x[:len(r)-1]])-x[3:len(r)+3])/(12*h)
 x=X[t]
 p0=(X[t+1]-X[t-1])/(2*dt)
 p4=(8*(X[t+1]-X[t-1])+X[t-2]-X[t+2])/(12*dt)
 a2=(X[t+1]+X[t-1]-2*x)/dt**2
 a4=(16*(X[t+1]+X[t-1])-X[t-2]-X[t+2]-30*x)/(12*dt**2)
 sl=slice(1,len(r)+1)
 g=grad(x)-x[sl]/r[:,None]
 weight=4*np.pi*h*taper(r)[0]
 def direct(p,a):
    b=grad(p)-p[sl]/r[:,None]
    return weight@np.mean(p[sl]**2+g*g/3+r[:,None]*(a[sl]*g+b*p[sl])/3,axis=1)
 acc=weight@np.mean(r[:,None]*g*(a4[sl]-a2[sl])/3,axis=1)
 return np.array([direct(p0,a2),direct(p4,a4),acc]).T
def run(name,h,dt,T=3010):
 ids=np.fromfile(name+'.bin',dtype='i',count=C*5).reshape(C,5)
 n=round(212/h)+1
 with Popen(['./core',str(h),str(dt),str(T),name+'.bin'],stdout=PIPE) as process:
    for t in [100,500,1500,3000]:
        z=np.frombuffer(process.stdout.read((round(20/dt)+1)*C*n*8)).reshape(-1,C,n).transpose(0,2,1).copy()
        ref=profile(z,dt,h,ids)
        deriv=tangent(z,dt,h,ids)
        for i,R in enumerate([80,120,160]):
            print(t,R,*ref[i],*deriv[i])
    assert process.wait()==0
if __name__=='__main__':run(sys.argv[1],*map(float,sys.argv[2:]))
