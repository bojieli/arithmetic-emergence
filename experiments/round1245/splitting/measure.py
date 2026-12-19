from radial import *
from pathlib import Path
from scipy.ndimage import uniform_filter1d
root=Path('../../round1242/binding/branches')
def obs(file,far=False):
 z=np.genfromtxt(file,delimiter=',',names=True)
 t=z['t'];p='f' if far else ''
 # ar+i ai is exp(+iωt), so negative temporal frequency cosine and sine coordinates
 a=z[p+'ar']+1j*z['d'+p+'ar']/m[0]
 b=-1j*(z[p+'ai']+1j*z['d'+p+'ai']/m[0])
 a=uniform_filter1d(a*np.exp(1j*.39*t),65)
 b=uniform_filter1d(b*np.exp(1j*.39*t),65)
 d=-np.unwrap(np.angle(a/b))
 rev=abs(a-b)**2/(2*(abs(a)**2+abs(b)**2))
 h=np.where(rev>=.5)[0]
 print(file.name,far,'dc',np.round(d[::512],4),'reverse',np.round(rev[::512],4),'cross',t[h[0]] if len(h) else 0)
 return t,d,rev
if __name__=='__main__':
 for kind in ['gauss','ground']:
  file=root/f'{kind}_0.5_4_3072.csv'
  obs(file);obs(file,True)
