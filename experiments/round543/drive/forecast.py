from model import *
c=np.loadtxt('selected.txt')
print('starts strength')
for x,y in zip(starts,B@c):print(int(x),y)
a,u,z=(.016*(y@c) for y in history(np.arange(0,1230.1,.05)))
print('max accel speed separation',max(abs(a)),max(abs(u)),max(abs(z)))
print('w h path origin end mean peak offset sep vmax amax')
for i,w in enumerate(freq):
 for h in (1,.5):
    x,u,p,e,m=model(f'raw/{i}_selected_{h}.npz')
    print(w,h,*[f'{k:.8g}' for k in [p[-1],p[-1]-e[-1],e[-1]/p[-1],(e[-121:]/p[-121:]).mean(),max(abs(m))/p[-1],max(abs(x[-121:]))/width[i],max(abs(x))/width[i],max(abs(u)),max(abs(savgol_filter(x,41,3,deriv=2,delta=.5)))]])
