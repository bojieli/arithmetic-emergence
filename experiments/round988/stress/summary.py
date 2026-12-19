from compare import *
def calc(h,d,T=1600,R=300):
 return np.stack([measure(q,h,d,T,R) for q in ['weak','mixed','pure']])
a=calc(.5,.04);b=calc(.5,.02);c=calc(.2,.02)
for label,x in [('coarse',a),('half step',b),('fine',c),('spatial change',c-b),('T1200 change',calc(.2,.02,1200)-c),('R200 change',calc(.2,.02,1600,200)-c),('temporal extrapolation', (4*b-a)/3)]:
 print(label,'max absolute ppm all 12',np.max(abs(x),axis=(0,1)).round(5))
x=(4*b-a)/3
for q,y in zip('WMP',x):
 print(q,'I+L−E, Bother, Bmean−L, stress closure, moment closure')
 print(y[:,[2,7,8,0,1]].round(4))
assert np.max(np.abs(c[:,:,:2]))<10
assert np.max(np.abs(x[:,:,:2]))<1
