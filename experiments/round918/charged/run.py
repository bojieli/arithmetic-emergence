import sys,subprocess,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
h,dt=map(float,sys.argv[1:3]);D=int(sys.argv[3]);T=800
L=int(1200/h)+5
pre=[]
for tag in ['weak',sys.argv[4]]:
 idx=data('tour')[0]
 _,U=profile(tag)
 U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
 r=np.arange(L)*h
 d=np.clip((96-r*c)/16,0,1)
 f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
 exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
 pre.append(f.tobytes())
t=np.arange(T+1)
exec('def mode'+Path('../../round843/response/run.py').read_text().split('def mode')[1].split('R=np.array')[0])
records=[]
for j in range(2):
 q=subprocess.check_output(['./scatter',str(L),str(h),str(dt),str(T),str(D)],input=idx.astype('i').tobytes()+np.bincount(cl).astype('i').tobytes()+(np.frombuffer(pre[0],'d')*float(__import__('os').environ['AMP'])).tobytes()+pre[j])

 nr=int(np.ceil(54/h))+1
 a,b=np.frombuffer(q,'d').reshape(T+1,2,65,nr).transpose(1,0,3,2)[:,:,:,cl]
 def mode1(x):return x.reshape(T+1,nr,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 u,v=mode1(a),mode1(b)
 R=36/c;r=h*np.arange(nr)
 P=CubicSpline(r,np.sum(abs(u)**2,axis=-1),axis=1)
 G=CubicSpline(r,2*r*r*np.sum((u.conj()*v).real,axis=-1),axis=1)
 x=G.integrate(0,R)/(P.integrate(0,R)-R*P(R))
 curvature=(-a[:,2]+16*a[:,1]-15*a[:,0])/(6*h*h)
 y=x[:,None]*b[:,0];z=.5*x[:,None]**2*curvature
 records.append([c*x,age(a[:,0],y),age(a[:,0],z)])
np.savez('path'+__import__('os').environ['AMP']+f'_{h}_{dt}.npz',x=records)
