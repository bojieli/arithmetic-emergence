from score import *
def read(pair,d,n):
 q=pair[0]
 iso='863/third' if q=='p' else '860/memory'
 b=np.loadtxt(f'../../round{iso}/isolated_{"l" if q=="w" else q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
 a=np.loadtxt(f'interim/{pair}{d}').reshape(n,2,3,10)
 assert np.all(a[:,0,1,0]==np.arange(n)) and np.all(a[:,0,1,2]==36)
 if pair=='pp':assert abs(a[:,0,1,6]-a[:,1,1,6]).max()<1e-7
 return CubicSpline(b,np.arange(1081),extrapolate=False)(a[:,0,1,6])
for d in [240,300]:
 n=int(np.ceil(2*d/c+160))+2
 try:a,b,p=[read(q+'p',d,n) for q in 'wmp']
 except FileNotFoundError:continue
 f=np.array([predict(q+'p',d,1) for q in 'mp'])
 m=rates(np.stack([b-a,p-a])*1e6,d).T
 e=f[:,:,1]-m;v=e-f[:,:,2]
 print(d,'measured pre post',m,'error',e,'after',v,'PM post residual',v[1,1]-v[0,1])
