from score import *
for d in [200,240,300]:
 def gap(f,i):
  x=np.load(f'{f}{i}_{d}_1.0_0.125.npz')['x'][:,:,:1073]
  return (x[1,0]-x[0,0])*1e6
 a,b=gap('charge',-1),gap('charge',1)
 aa,bb=gap('scalar',-1),gap('scalar',1)
 r=z['R'][:,list(z['D']).index(d),:,:1073]
 one,full=(r[1]-r[0])*1e6
 l80,l120=gap("loc",80),gap("loc",120)
 y=np.stack([full-one,a-aa,b-bb,(b-bb)-(a-aa),a-measured(d),b-measured(d),bb-measured(d),l80-measured(d),l120-measured(d)],axis=1)
 g=CubicSpline(np.arange(1073),y)
 print('D,window,linear charged, nonlinear charged direct/return, mixed, direct and ret residual, no charged residual, cut80 residual, cut120 residual')
 for label,v in [('late',np.arange(900,1073)),('middle',np.arange(720,901)),('post',np.arange(40,161)+2*d/c)]:
  print(d,label,*np.round(np.polyfit(v,g(v),1)[0],6))
