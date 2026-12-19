import glob,numpy as np
for fn in sorted(glob.glob('*.txt')):
 if not fn.startswith(('cal','probe','long','orig','rev')):continue
 a=np.loadtxt(fn,skiprows=1)
 t=a[:,0]
 if fn.startswith('cal'):
  e=a[:,3]/a[0,3]
  print(fn,'peak rise after 500 %.4g final retained %.4g'%((e[t>=500]-np.minimum.accumulate(e[t>=500])).max(),e[-1]))
 elif fn.startswith('probe'):
  _,b,h,eps=fn[:-4].split('_')
  om=float(np.load('sol'+b+'.npz')['w'])
  a=a[t>=1000];t=a[:,0];w=np.hanning(len(t));w/=sum(w)
  def P(y):return -4*np.pi/5*np.sum((y[...,0:10]*y[...,10:].conj()).real,axis=-1)/float(eps)**2
  def harm(k):
   z=(w*np.exp(-1j*k*om*t))@a[:,8:]
   return 2*P(z)
  print(fn,t[-1],'power/eps² direct %.6g 2w %.6g 3w %.6g'%(w@P(a[:,8:]),harm(2),harm(3)))
 else:
  if t[-1]<4000:continue
  y=a[t==1000][0];z=a[-1]
  print(fn,t[-1],'flux/E %.6g bal/E %.3g totalbal/E %.3g E25 %.4f -> %.4f E100 %.4f -> %.4f'%((z[6]-y[6])/a[0,4],(z[3]-y[3]+z[6]-y[6])/a[0,4],(z[4]+z[7]-a[0,4])/a[0,4],*[a[(t>=s)&(t<s+1000),j].mean() for j in [1,3] for s in [1000,t[-1]-1000]]))
