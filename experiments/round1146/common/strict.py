from verify import *
d=np.load('tables/tight-s.npz');x=d['x'];y=d['y']
yy=y.copy()
for i in range(1,len(y)):
 dx=x[i]-x[i-1]
 lo=np.nextafter(yy[i-1]+1.25*dx,np.inf)
 hi=np.nextafter(yy[i-1]+2.25*dx,-np.inf)
 yy[i]=min(hi,max(lo,y[i]))
slopes=np.diff(yy)/np.diff(x)
print('strict slopes',min(slopes),max(slopes))
assert min(slopes)>1.25 and max(slopes)<2.25
for tag in cases['joint']:
 p,t=get(tag)
 print(tag,*table_score(np.interp(p,x,yy),t))
np.savez_compressed('tables/strict.npz',x=x,y=yy)
