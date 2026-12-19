import sys,numpy as np
sys.path.insert(0,'../../round1000/time')
from evaluate import run,center,c,demod,slope
def rest(folder,j,vol):
    f=folder+'/rest_p200_.02_720_2'
    a=np.loadtxt(f+'.txt').reshape(721,2,3,10)[:,0,j]
    z=center(np.load(f+'.vol.npy',mmap_mode='r'),[28,36,42][j],2) if vol else a[:,3]
    return slope(demod(z/c,a[:,6])[0])
for j,vol in [(1,False),(0,False),(2,False),(1,True)]:
    roots=['../../round985/finewalk','.']
    a,b=[run(f,h=".02",j=j,vol=vol) for f in roots]
    v,w=[rest(f,j,vol) for f in roots]
    print('rotation change',b-a,'sensitivity',abs(b[0,-2:]-a[0,-2:])>2,'rest change',w-v,abs(w-v)>.1*abs(v))
