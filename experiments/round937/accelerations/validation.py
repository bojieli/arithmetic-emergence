from calc import *
from scipy.signal import savgol_filter
def correction(D,tag,rad=1,width=49,meas=True):
 t,ages,x,v,_=run(D,tag)
 d=D/c
 r=Path('../../round902/roundtrip')
 path=f'uniform_{tag[0]}w{D}_.04_1080_2.txt'
 a=np.loadtxt(r/path).reshape(1081,2,3,10)[:,0,rad,3]/c
 if meas:
  x[0]=cs(np.arange(1081),savgol_filter(a,width,3))(t)
  v[0]=cs(t,x[0])(t,1)
 q=charge('weak',d)
 X=cs(t,x[1]);V=cs(t,v[1])
 s0=t-d+x[0];s=s0
 for i in range(5):s=s0+X(np.maximum(s,0))
 w=V(np.maximum(s,0));b=-q(s)*np.sqrt((1+w)/(1-w))/(t-s)
 y=-q(t-d)/d-(1+b)*np.sqrt(1-v[0]**2)+1.
 return cs(t,y).antiderivative()
for D in (200,240,300):
 for rad,width in [(1,0),(1,31),(1,49),(1,81),(0,49),(2,49)]:
  def p(tag):return correction(D,tag,rad,width,meas=width>0)
  a=p('mixed');b=p('weak')
  print(D,rad,width,'post and late',*[np.polyfit(v,(a(v)-b(v))*1e6,1)[0] for v in [np.arange(40,161)+2*D/c,np.arange(900,1073)]])
