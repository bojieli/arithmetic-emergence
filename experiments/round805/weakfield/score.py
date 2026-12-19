import sys
sys.path.insert(0,'../../round802/center')
from measure import *
for law in ['tour','balanced']:
 for lo in [40,60]:
  def zero(tag):return fit(f'../../round802/center/{law}_{tag}_.04_0_240.txt',lo)
  w=zero('0')[1]
  v0,w0=zero('.50')[:2];u=v0/np.sqrt(1-(w0/w)**2)
  for mode in (['.30','.50'] if law=='tour' else ['.50']):
   v=zero(mode)[0]
   pred=np.array([v*v-u*u,w*v*np.sqrt(1-(v/u)**2)])
   ys=[]
   for g in ['.0003','.00015','.000075']:
    root='../../round801/tracking/' if g=='.0003' else ''
    try:plus,minus=[fit(f'{root}{law}_{mode}_.04_{sg}{g}_240.txt',lo) for sg in ['','-']]
    except FileNotFoundError:continue
    odd=(plus-minus)/(2*float(g))
    ys.append(odd[[2,4]]/pred-1)
   if len(ys)==3:
    intercept=np.polyfit([1,.25,.0625],ys,1)[1]
    print(law,lo,mode,'relative errors a phase',np.round(ys,7),'limit',intercept,'change',ys[2]-ys[0])
