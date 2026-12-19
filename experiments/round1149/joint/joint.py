import sys,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,stats,rc,W,C,F,calc,intervals
L='../../round1136/convergence/compact/'
H='../../round1142/spatial/compact/'
S='../../round1142/spatial/'
A=np.sqrt(.75)
def score(c,tag):
 print(tag)
 return obs(*c,.5)
def radial(path):
 return calc(path,W,path)
def delta(path,p,v):
 d=radial(path)-p
 print(path,'radial minus full phase max rad, age correction max rms ppm',max(abs(d)),intervals(d/np.median(np.diff(p)),v))
def free():
 def signal(h,v):
  q=np.load(S+f'fine-{h}-0.05-{v}.npy')
  return -np.unwrap(np.angle(q))
 return np.array([signal(.5,v)-signal(1.,v) for v in [0.,.5]])
base=np.array([calc(C+'rest',W),calc(F+'scaled',W)])
time=np.array([calc(L+'rest',W),calc(L+'fast',W)])
delta('../../round1124/overtone/radialtime.bin',base[0],0.)
delta('radial1.bin',time[0],0.)
xr=radial('radial.bin');sr=radial('radial05.bin')
print('radial mixed vs h1 cylinders, max phase and max rms inverse proxy',max(abs(xr-sr-(time[0]-base[0]))),intervals((xr-sr-(time[0]-base[0]))/np.median(np.diff(xr)),0.))
f=score(time+free(),'free forecast')
if '--early' in sys.argv:sys.exit(0)
space=np.array([calc(H+'rest',W),calc(H+'scaled',W)])
delta('radial05.bin',space[0],0.)
predict=space+time-base
y=score(predict,'tensor prediction')
print('vs free forecast');stats(f,y,.5)
x=score(base,'h1 dt.05');t=score(time,'h1 dt.025');s=score(space,'h.5 dt.05')
d=t[2]+s[2]-x[2]
print('direct age prediction worst, and max rms gap to predicted phases',rc.windows(d),intervals(d-y[2],.5))
print('using radial reference on same predicted moving trajectory');stats(y,score([xr,predict[1]],'radial'),.5)
if '--forecast' in sys.argv:sys.exit(0)
z=calc('compact/scaled',W)
r=score([xr,z],'radial joint')
ref='compact/rest' if '--ref' not in sys.argv else sys.argv[sys.argv.index('--ref')+1]
if Path(ref+'.npz').exists():
 rest=calc(ref,W);delta('radial.bin',rest,0.)
else:
 print('no cylindrical reference yet');rest=xr
j=np.array([rest,z]);q=score(j,'joint')
print('vs radial');stats(q,r,.5)
print('vs free');stats(q,f,.5)
print('vs predicted');stats(q,y,.5)
print('direct mixed age max rms',intervals(q[2]-d,.5))
print('temporal change at h=.5');stats(s,q,.5)
print('spatial change at dt=.025');stats(t,q,.5)
for k in (4,2):
 full=(4*2**k*j-4*time-2**k*space+base)/(3*(2**k-1))
 a=score(full,'conditional joint Richardson space order '+str(k))
 aa=(4*2**k*q[2]-4*t[2]-2**k*s[2]+x[2])/(3*(2**k-1))
 print('direct Richardson ages worst, max rms disagreement',rc.windows(aa),intervals(aa-a[2],.5))
