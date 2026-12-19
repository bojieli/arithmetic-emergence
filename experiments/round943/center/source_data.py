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
