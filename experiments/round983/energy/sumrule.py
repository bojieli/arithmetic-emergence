from pathlib import Path
import numpy as np,sys
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
def launchenergy(tag,h=.5):
 _,U=profile(tag)
 U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
 r=np.arange(round(180/h)+1)*h
 d=np.clip((96-r*c)/16,0,1)
 F,Ft=U[:,:,np.rint(r/.02).astype(int)]*(d**3*(10+d*(-15+6*d)))
 Fr=CubicSpline(r,F,axis=-1)(r,1)
 nb=data('tour')[0]
 a=F*(2+F)
 M=(4*a-a[nb[:,1:]].sum(axis=1))/8
 e=(.5*(Ft**2+Fr**2)+a*M/8).mean(axis=0)
 return simpson(e*r*r,x=r)
def wgt(u,w):
 x=np.clip((u-225)/w,0,1)
 return 30*x*x*(1-x)**2/w
if __name__=='__main__':
 for tag in ['weak','mixed','pure']:
  e=launchenergy(tag)
  print(tag,'energy .5, .2',e,launchenergy(tag,.2))
  b=np.load(f'../../round931/retarded/{tag}_1.0_0.125.npy')
  for w in [150,300,450,600]:
   vals=[]
   for R in [150,200,250]:
    t=np.arange(len(b));u=t-R
    vals.append(simpson(-R*b[:,R]*wgt(u,w),x=t)/e)
   print(tag,w,*vals)
