from harmonic import *
for dt in [.125,.0625]:
 for tag,p in periods.items():
  q=np.load(root/f'fold_{tag}_2.0_{dt}_8640_10000_145.npz')
  x=q['A'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
  y=q['Y'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
  I=slice(540,8641)
  w=slope(t[I],q['phase'][I]);u=t[I]-t[I].mean()
  def combined(x,y):
   o=w
   for _ in range(6):
    K=np.hanning(len(u))*np.exp(-1j*u*o)
    F=K@x;G=(K*(-1j*u))@x;J=(K*(-u*u))@x
    g=np.vdot(F,G).real
    h=np.vdot(F,J).real+np.vdot(G,G).real
    o-=g/h
   R=K@y;S=(K*(-1j*u))@y
   return o,-(np.vdot(F,S)+np.vdot(R,G)).real/h/o*1e6
  o,d=combined(x[I],y[I])
  # constant final common age shift acts on the isolated trajectory as a translation
  xdot=CubicSpline(t,x)(t,1)
  _,common=combined(x[I],-.37986*xdot[I])
  a=[combined(x[I,j],y[I,j])[1] for j in range(x.shape[1])]
  print(tag,dt,'multichannel, common, channels',np.round([o,d,common,*np.percentile(a,[0,25,50,75,100])],7))
