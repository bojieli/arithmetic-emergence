from measure import *
x=np.linspace(0,108,241)
vol=np.exp(-(r[None,:,None]**2+(z-x[:,None,None])**2)/128)*np.where(r==0,.25,r)[None,:,None]
for R in [40,55,65]:
 y,d=track(vol,x+1.3,R)
 print(R,abs(y-x).max(),d)
 assert abs(y-x).max()<.001
