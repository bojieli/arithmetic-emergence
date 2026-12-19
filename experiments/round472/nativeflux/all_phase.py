import glob,numpy as np
pred={.394591845:5.918915645661717e-09,.4089:3.1649825075174265e-07,.412:1.4947771291482655e-09}
for f in sorted(glob.glob('[rtf]0*.txt')):
 a=np.loadtxt(f,skiprows=1);n=len(a)//10000
 if n<3:continue
 w=float(f[1:].split('_')[0]);P=pred[w]
 x=a[:n*10000].reshape(n,10000,10)
 ww=np.hanning(10000);ww/=ww.sum()
 y=np.einsum('i,jik->jk',ww,x)
 d=(y[-1]-y[1])/((n-2)*10000)
 flux=(x[-1,:,6]-x[1,:,6])/((n-2)*10000)
 print(f,'t',n*10000,'FM,work,dE500,IFω,dIω,Tω,phasesd',' '.join('%.6g'%k for k in np.array([d[6],d[7],-d[3],d[9]*w,d[8]*w,(d[8]+d[9])*w,np.std(flux)])/P))
 print('   power ratio',np.round(np.diff(y[:,6])/10000/P,5))
