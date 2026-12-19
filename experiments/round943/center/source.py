from transfer import *
def data(d,k,j):
 root=Path('../../round'+{200:'791/uniform',240:'811/distance',300:'836/forecast'}[d])
 q=np.loadtxt(root/f'uniform_{k}w{d}_.04_720_2.txt').reshape(721,2,3,10)[:,1,j]
 assert q[0,4]>0
 raw=-q[:,3]/c
 trend,v,_=demod(raw,q[:,6])
 t,w,x,y,g=run(d,names[k])
 return raw,trend,v,CubicSpline(t,x[1])(np.arange(721)),CubicSpline(t,y[1])(np.arange(721))
def rms(x):return np.mean(x*x)**.5
for d in [200,240,300]:
 for j in [1,0,2]:
  a,b=[np.array(data(d,k,j)) for k in ['w','m']]
  raw,trend,v,x,y=b-a
  u=np.arange(560,721)
  print('source',d,j,'raw x720, demod, point, RMS raw demod, mean velocity vs point',*np.round([raw[-1],trend[-1],x[-1],rms((raw-x)[u]),rms((trend-x)[u]),v[u].mean(),y[u].mean()],7))
for d in [200,240,300]:
 for v in [np.arange(720,901),np.arange(900,1073)]:
  print('detector',d,v[0],'window, rms pos raw demod SG, kin demod SG point')
  for width in [41,65,91,121]:
   E=[]
   for tag in ['weak','mixed']:
    x,ph=get(d,tag)
    a,b,_=demod(x,ph,width)
    X,V,A=point(d,tag)
    s=savgol_filter(x,width,2)
    k=savgol_filter(x,width,2,deriv=1)
    E.append(np.stack([x-X,a-X,s-X,*[-1.e6*np.sqrt(1-q**2) for q in [b,k,V]]]))
   y=E[1]-E[0]
   print(width,*np.round([*[rms(u[v]) for u in y[:3]],*[rate(u,v) for u in y[3:]]],7))
