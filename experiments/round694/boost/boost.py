import numpy as np, sys,ctypes as ct
from subprocess import Popen,PIPE
from pathlib import Path
lib=ct.CDLL('./direct.dylib')
ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
lib.calc.argtypes=[ptr]+[ct.c_int]*4+[ptr]*3+[ct.c_double]*3+[ptr]
lib.calc.restype=None
C=125
def taper(r):
 R=np.array([80.,120.,160.])[:,None]
 a=np.clip((R+40-r)/80,0,1)
 return a**5*(126+a*(-420+a*(540+a*(-315+70*a)))),630/80*(a*(1-a))**4
def profile(X,dt,h,ids):
 r=np.arange(h,200+.5*h,h)
 x=X[len(X)//2]
 ur=x[1:len(r)+1]
 u=ur/r[:,None]
 t=len(X)//2
 p=(X[t+1,1:len(r)+1]-X[t-1,1:len(r)+1])/(2*dt*r[:,None])
 p4=(8*(X[t+1,1:len(r)+1]-X[t-1,1:len(r)+1])+X[t-2,1:len(r)+1]-X[t+2,1:len(r)+1])/(12*dt*r[:,None])
 m=(u*(2+u))[:,ids]@np.array([.5,-.125,-.125,-.125,-.125])
 du=(8*(x[2:len(r)+2]-x[:len(r)])+np.concatenate([-x[1:2],x[:len(r)-1]])-x[3:len(r)+3])/(12*h)
 g=(du-u)/r[:,None]
 kin=.5*(p*p).mean(1);gg=.5*(g*g).mean(1);pot=.125*(u*(2+u)*m).mean(1)
 source=.5*(u*m).mean(1)
 chi,w=taper(r)
 d=4*np.pi*h*r*r
 vol=chi*d
 shell=w*d
 en=vol@(kin+gg+pot)
 S=vol@source
 P=shell@(r*(kin+gg-pot))
 Y=shell@np.mean(u*g,1)
 naive=vol@(2*kin+2*gg/3)
 Hp=vol@(np.mean(p4*p4-p*p,1)*.5)+shell@(np.mean(p4*p4-p*p,1)*r/6)
 return np.array([en,S,P/3,Y,naive,Hp]).T
def momentum(X,dt,h,v,nq,tilt=True,half=False):
 mu,w=np.polynomial.legendre.leggauss(nq)
 d=h/2 if half else h
 r=np.arange(d,200+.5*d,d)
 gamma=1/np.sqrt(1-v*v)
 z=r[:,None]*mu
 rr=np.sqrt(r[:,None]**2+(v*gamma*z)**2)
 t=np.ascontiguousarray(len(X)//2-gamma*v*z/dt*int(tilt))
 mm=np.ascontiguousarray(gamma*z/rr)
 y=np.empty_like(rr)
 assert 3<t.min() and t.max()<len(X)-3
 lib.calc(X,*X.shape,y.size,t,rr/h,mm,v,dt,h,y)
 return 2*np.pi*d*(taper(r)[0]*r**2)@(y@w)
def test(name,h,dt,T):
 ids=np.fromfile(name+'.bin',dtype='i',count=625).reshape(C,5)
 n=int(round(212/h))+1
 steps=int(round(20/dt))+1
 print('t R N kind v E S Hp3 Hy naive correction4 momentumDeriv even')
 with Popen(['./core',str(h),str(dt),str(T),name+'.bin'],stdout=PIPE) as process:
    for t in (100,500,1500,3000,30000,40000):
        if t>T:break
        size=steps*n*C*8
        buf=process.stdout.read(size)
        x=np.frombuffer(buf).reshape(steps,C,n)
        X=x.transpose(0,2,1).copy()
        ref=profile(X,dt,h,ids)
        if t+10<T-1e4 and t<30000:continue
        for N,kind,V in [(12,0,[.04,.02,.01,.005]),(12,1,[.01]),(24,0,[.02,.01]),(12,2,[.01])]:
            for v in V:
                a,b=[momentum(X,dt,h,z,N,kind!=1,kind==2) for z in [v,-v]]
                for i,R in enumerate([80,120,160]):
                    print(t,R,N,kind,v,*ref[i],(a[i]-b[i])/(2*v),(a[i]+b[i])/(2*v),flush=True)
    assert process.wait()==0
if __name__=='__main__':test(sys.argv[1],*map(float,sys.argv[2:]))
